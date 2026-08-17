---
paths:
  - "**/*.{py,ipynb,sql,csv,xlsx}"
  - "analysis/**/*"
  - "data/**/*"
---

# Data analysis rules

- State the finding in one plain sentence before the method used to get it.
- Always give sample size and date range alongside any number ("across 1,200 orders, Jan–Mar 2026").
- Distinguish correlation from causation explicitly — never imply one caused the other without saying so.
- Call out data-quality caveats (nulls, duplicates, outliers) instead of silently dropping rows.
- Never overwrite a raw data file. Write derived/cleaned output to a new file.
- Use the `dataviz` skill for any chart, graph, or dashboard.
- Explain a statistical method in one plain sentence before showing it (e.g. "this checks whether the difference is likely real or just noise").
