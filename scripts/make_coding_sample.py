"""Phase 3 step 1 — draw the stratified open-coding sample from analysis/mentions.csv.

Stratified across source x year, proportional to the corpus, so no single source
or period shapes the codebook. Fixed seed so the draw is reproducible and quotable
in the deck's method section.

Writes:
  analysis/coding-sample.csv   the mentions to open-code by hand
  analysis/coding-sample.md    a readable version for actually reading them
  analysis/sample-reserve.csv  everything not drawn, the pool the sealed
                               validation set is drawn from later (kept disjoint)
"""
import csv, random, sys, collections

N = int(sys.argv[1]) if len(sys.argv) > 1 else 150
SEED = 2026

rows = list(csv.DictReader(open("analysis/mentions.csv")))
random.seed(SEED)

# strata = source x year
def stratum(r):
    return (r["source"], r["date"][:4] if r["date"] else "unknown")

buckets = collections.defaultdict(list)
for r in rows:
    buckets[stratum(r)].append(r)

# proportional allocation, largest-remainder so the total lands exactly on N
total = len(rows)
exact = {k: len(v) * N / total for k, v in buckets.items()}
alloc = {k: int(v) for k, v in exact.items()}
short = N - sum(alloc.values())
for k, _ in sorted(exact.items(), key=lambda kv: kv[1] - int(kv[1]), reverse=True)[:short]:
    alloc[k] += 1

picked = []
for k, v in buckets.items():
    take = min(alloc[k], len(v))
    picked += random.sample(v, take)

picked_ids = {r["mention_id"] for r in picked}
reserve = [r for r in rows if r["mention_id"] not in picked_ids]

fields = list(rows[0].keys())
for path, data in (("analysis/coding-sample.csv", picked),
                   ("analysis/sample-reserve.csv", reserve)):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(data)

# readable version — the point of open coding is that a human reads these properly
with open("analysis/coding-sample.md", "w") as f:
    f.write(f"# Open-coding sample — {len(picked)} mentions\n\n")
    f.write(f"Drawn from analysis/mentions.csv (n={total}), stratified by source x year, seed {SEED}.\n")
    f.write("Read these and let the driver categories emerge. Do not start from a guessed list.\n\n---\n\n")
    for i, r in enumerate(sorted(picked, key=lambda x: (x["source"], x["date"])), 1):
        f.write(f"## {i}. `{r['mention_id']}`\n\n")
        f.write(f"*{r['source']} · {r['date']} · {r['myntra_flag']} · basis: {r['basis']}*\n\n")
        f.write(f"> {r['span'].strip()}\n\n")
        f.write(f"**Restated:** {r['restatement']}\n\n")
        if r.get("note"):
            f.write(f"**Extractor note:** {r['note']}\n\n")
        f.write("---\n\n")

print(f"drew {len(picked)} of {total}; reserve {len(reserve)}")
print("by source:", dict(collections.Counter(r["source"] for r in picked)))
print("by year:  ", dict(sorted(collections.Counter(r["date"][:4] for r in picked).items())))
