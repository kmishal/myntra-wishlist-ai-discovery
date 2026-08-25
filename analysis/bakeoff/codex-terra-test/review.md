# Codex Terra workflow-portability test — internal review

**Status:** dry run only; excluded from project evidence and every published denominator  
**Run:** 22 Aug 2026  
**Reference:** Claude Sonnet 5 results produced under the approved Phase 2 method  
**Candidate:** `gpt-5.6-terra`, medium reasoning, through the project Codex custom agent  
**Sample:** 100 existing rows across two purposively selected 50-row batches

## Question and decision

Can the Codex version of `track-a-filter`, pinned to Terra medium, reproduce the established Sonnet workflow closely enough to justify reopening the model lock?

**Decision: no.** Terra matched most verdicts, but the three verdict disagreements included one clear missed positive, one likely over-admission and one genuinely debatable boundary. Five additional rows kept the verdict but changed its basis, usually by assigning the parent comment's seeking behaviour to a reply that was giving advice. The existing Sonnet lock remains in place.

This is a workflow-portability test, not a controlled model benchmark. Sonnet is the established reference, not objective ground truth.

## Experiment configuration

| Control | Implementation |
|---|---|
| Rule | Both outputs judged the rows under `analysis/relevance-rule.md` v0.2.1 |
| Inputs | `data/clean/filter-batches/batch-005.csv` and `batch-006.csv` |
| Reference outputs | `data/clean/filter-results-v2/batch-005-result.csv` and `batch-006-result.csv` |
| Candidate outputs | `analysis/bakeoff/codex-terra-test/batch-005-result.csv` and `batch-006-result.csv` |
| Batch selection | Batch 005 was positive-rich; Batch 006 had no Sonnet positives |
| Context isolation | One fresh custom subagent per batch; no earlier batch or output supplied |
| Candidate model | Custom agent pinned to `gpt-5.6-terra` with `model_reasoning_effort = "medium"` |
| Blinding | Sonnet result files were not provided to the Terra workers |
| Output | Five columns in input order: `item_id`, `strict`, `inclusive`, `basis`, `reason` |

The two agent wrappers were functionally aligned but not byte-identical. The Claude agent contains more examples and explanation of the reason field; the Codex agent adds a methodology gate and compresses some wording. Both point to the same operative rule and named batch. This prevents a public claim of an identical-prompt model benchmark.

## Contract checks

All four result files passed the mechanical checks:

- 50 rows per file and 100 rows in the combined comparison.
- No missing, duplicated or reordered `item_id` values.
- Only permitted verdict and basis values.
- Every strict `yes` was also inclusive `yes`.
- Every reason was 15 words or fewer.
- No existing reference result or relevance-rule file was rewritten by the test.

## Results

| Batch | Sonnet strict / inclusive | Terra strict / inclusive | Strict agreement | Inclusive agreement | Basis agreement | Rows with any difference |
|---|---:|---:|---:|---:|---:|---:|
| 005 | 9 / 9 | 8 / 8 | 49/50 (98%) | 49/50 (98%) | 44/50 (88%) | 6 |
| 006 | 0 / 0 | 1 / 2 | 49/50 (98%) | 48/50 (96%) | 48/50 (96%) | 2 |
| **Combined** | **9 / 9** | **9 / 10** | **98/100 (98%)** | **97/100 (97%)** | **92/100 (92%)** | **8** |

The equal combined strict count is misleading. Sonnet and Terra both returned nine strict positives, but Terra missed one Sonnet positive and added a different strict positive. The errors cancelled at the aggregate while changing which evidence would enter the analysis.

No chart is used: with only two purposively selected batches, the exact comparison table and row audit communicate the result more faithfully.

Across the 100 rows:

- Three rows differed on at least one verdict.
- Five additional rows agreed on both verdicts but differed on `basis`.
- Relative to the Sonnet reference, Terra had one strict false negative and one strict false positive.
- Relative to the Sonnet reference, Terra had one inclusive false negative and two inclusive false positives.

## Every disagreement

The reviewer read each item's own text, its optional context, the written rule and both outputs after the run. This was not a blind adjudication. The judgement below is qualitative error analysis, not an independent accuracy estimate.

| Item | Sonnet | Terra | Difference | Human review |
|---|---|---|---|---|
| `reddit-jaq9iiy` | yes / yes / `episode` | no / no / `none` | Verdict | **Sonnet favoured.** The item itself names specific beauty products and explicitly describes delaying or eyeing them before purchase. |
| `reddit-ml33av1` | yes / yes / `advice` | yes / yes / `seeking` | Basis only | **Sonnet favoured.** The item is a recommendation reply; the active seeking appears in its parent context. |
| `reddit-mveqeq8` | yes / yes / `seeking` | yes / yes / `episode` | Basis only | **Sonnet favoured.** The item's own text directly asks which retailer has better quality. |
| `apple-9418912877` | yes / yes / `pattern` | yes / yes / `episode` | Basis only | **Debatable.** The text is first-person but spans several cancellations and products, making either episode or pattern plausible. |
| `reddit-oja15ft` | yes / yes / `advice` | yes / yes / `seeking` | Basis only | **Sonnet favoured.** The item recommends sources; the parent is the person seeking reassurance. |
| `reddit-j75w6h2` | yes / yes / `advice` | yes / yes / `seeking` | Basis only | **Sonnet favoured.** The reply supplies an alternative retailer; it is not itself a request. |
| `reddit-koh658h` | no / no / `none` | yes / yes / `advice` | Verdict | **Debatable.** The reply states an applicator trade-off, but the fuller product doubt lives in the parent context. |
| `play-0081f861-faa3-44bf-99fd-8152ccbde167` | no / no / `none` | no / yes / `pattern` | Verdict | **Sonnet favoured.** It describes repeated quality failures and platform distrust but no specific desired item or saved-item group. |

Manual review therefore favoured Sonnet on six disagreements and treated two as genuinely debatable.

## Observed error pattern

The main Terra-medium weakness was evidence attribution, not schema compliance.

1. **Reply versus parent.** Three basis-only differences changed `advice` to `seeking`, even though the item was the reply and the seeker lived in context.
2. **Specific-item gate.** Terra admitted a general platform-trust complaint under the inclusive rule without a specific desired item or saved-item group.
3. **Long-text attention.** Terra missed explicit pre-purchase hesitation embedded inside a long product review.
4. **Basis boundaries.** Terra sometimes chose `episode` where the reference used `seeking` or `pattern`.

These are observed behaviours in this sample. The outputs do not establish why the models differ internally, and the test does not support claims about architecture, training data or universal capability.

## Reproducible calculation

The agreement figures can be recomputed with the standard library only:

```python
import csv
from pathlib import Path

root = Path(".")
totals = {"rows": 0, "strict": 0, "inclusive": 0, "basis": 0}

for batch in ("005", "006"):
    sonnet_path = root / f"data/clean/filter-results-v2/batch-{batch}-result.csv"
    terra_path = root / f"analysis/bakeoff/codex-terra-test/batch-{batch}-result.csv"

    with sonnet_path.open(encoding="utf-8-sig", newline="") as file:
        sonnet = list(csv.DictReader(file))
    with terra_path.open(encoding="utf-8-sig", newline="") as file:
        terra = list(csv.DictReader(file))

    assert len(sonnet) == len(terra) == 50
    assert [row["item_id"] for row in sonnet] == [row["item_id"] for row in terra]

    for reference, candidate in zip(sonnet, terra):
        totals["rows"] += 1
        for field in ("strict", "inclusive", "basis"):
            totals[field] += reference[field] == candidate[field]

print(totals)
# {'rows': 100, 'strict': 98, 'inclusive': 97, 'basis': 92}
```

## Method decision

- Keep Claude Sonnet 5 as the evidence-producing model for the current run.
- Keep Terra medium available for dry runs, inspection and workflow QA only.
- Do not mix Terra classifications into the existing evidence.
- If the model lock is reconsidered, run a new sealed evaluation with independent human labels and rerun every affected batch under the selected model.

## Public-source validation

- [OpenAI's model documentation](https://learn.chatgpt.com/docs/models) lists `gpt-5.6-terra`.
- [OpenAI's subagent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents) documents per-agent model and `model_reasoning_effort` configuration and describes medium as a balanced default.
- [Anthropic's model overview](https://platform.claude.com/docs/en/about-claude/models/overview) lists Claude Sonnet 5.
