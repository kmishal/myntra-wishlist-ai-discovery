"""Phase 3 steps 5-6 — draw the sealed validation set and the repeat-check list.

Excludes anything already shown as an example in the codebook or the classify prompt.
A mention the labeller has already seen argued for a driver is not a blind label.

Writes:
  analysis/validation-set.csv    100 mentions, driver/severity columns BLANK - Kaustubh fills these
  analysis/validation-set.md     the same 100, readable, for actually doing the labelling
  analysis/repeat-check.csv      30 mention_ids re-run late in Phase 4 to measure self-consistency
"""
import csv, random, re, collections

SEED = 2026
N_VAL, N_REPEAT = 100, 30

rows = {r["mention_id"]: r for r in csv.DictReader(open("analysis/mentions.csv"))}
reserve = [r["mention_id"] for r in csv.DictReader(open("analysis/sample-reserve.csv"))]

# every mention_id quoted as an example anywhere the labeller will have read
shown = set()
for path in ("analysis/codebook.md", "analysis/classify-prompt.md", "analysis/coding-sample.md"):
    shown |= set(re.findall(r"\b((?:reddit|apple|play)-[A-Za-z0-9-]+-m\d+)\b", open(path).read()))

pool = [m for m in reserve if m not in shown]
print(f"reserve {len(reserve)} - shown as examples {len(set(reserve) & shown)} = pool {len(pool)}")

# stratify the validation draw by source x year, same method as the coding sample
random.seed(SEED)
buckets = collections.defaultdict(list)
for m in pool:
    r = rows[m]
    buckets[(r["source"], r["date"][:4])].append(m)
exact = {k: len(v) * N_VAL / len(pool) for k, v in buckets.items()}
alloc = {k: int(v) for k, v in exact.items()}
for k, _ in sorted(exact.items(), key=lambda kv: kv[1] - int(kv[1]), reverse=True)[:N_VAL - sum(alloc.values())]:
    alloc[k] += 1
val = [m for k, v in buckets.items() for m in random.sample(v, min(alloc[k], len(v)))]

# repeat check: drawn from the whole corpus, may overlap the validation set - it measures
# the engine against itself, not against a human, so prior exposure is irrelevant
repeat = random.sample(sorted(rows), N_REPEAT)

LABEL_COLS = ["driver", "severity", "confidence", "category", "segment", "is_workaround", "labeller_note"]
with open("analysis/validation-set.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["mention_id", "span", "restatement", "source", "date"] + LABEL_COLS)
    for m in sorted(val):
        r = rows[m]
        w.writerow([m, r["span"], r["restatement"], r["source"], r["date"]] + [""] * len(LABEL_COLS))

with open("analysis/repeat-check.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["mention_id"]); w.writerows([[m] for m in sorted(repeat)])

with open("analysis/validation-set.md", "w") as f:
    f.write(f"# Validation set — {len(val)} mentions to hand-label\n\n")
    f.write("**Label these before any Phase 4 output exists.** Labelling after seeing the\n")
    f.write("engine's answers is agreement, not validation, and there is no second chance at it.\n\n")
    f.write("Fill `driver`, `severity`, `confidence`, `category`, `segment` and `is_workaround`\n")
    f.write("in `analysis/validation-set.csv`. Work from `analysis/codebook.md` — the same file\n")
    f.write("the engine gets. If a mention is genuinely unclassifiable, write `other`; that is a\n")
    f.write("real answer and the engine is allowed to say it too.\n\n")
    f.write("Severity: only `delayed`/`diverted`/`dropped` when the text says what happened to\n")
    f.write("the purchase. Otherwise `not_stated`. Do not read an outcome out of someone's tone.\n\n---\n\n")
    for i, m in enumerate(sorted(val), 1):
        r = rows[m]
        f.write(f"## {i}. `{m}`\n\n*{r['source']} · {r['date']}*\n\n> {r['span'].strip()}\n\n")
        f.write(f"**Restated:** {r['restatement']}\n\ndriver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___\n\n---\n\n")

print(f"validation set {len(val)} | repeat check {len(repeat)}")
print("val by source:", dict(collections.Counter(rows[m]["source"] for m in val)))
