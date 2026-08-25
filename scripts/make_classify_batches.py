"""Phase 3 step 7 — split all mentions into classification batches.

Two things this has to get right:
  - Sources are interleaved, so a checkpoint at batch 5 sees a representative mix rather
    than 200 Reddit rows followed by 200 app-store rows.
  - The 100 sealed validation mentions are spread evenly and carry NO marking. If a batch
    file said which rows were being graded, the grade would be worthless.
"""
import csv, random, os, collections

SEED, N_BATCHES = 2026, 10
rows = list(csv.DictReader(open("analysis/mentions.csv")))
sealed = {r["mention_id"] for r in csv.DictReader(open("analysis/validation-set.csv"))}

random.seed(SEED)
# deal sealed and unsealed separately, then merge, so neither clumps
sealed_rows = [r for r in rows if r["mention_id"] in sealed]
other_rows = [r for r in rows if r["mention_id"] not in sealed]
for group in (sealed_rows, other_rows):
    group.sort(key=lambda r: (r["source"], r["date"]))   # interleave sources
    random.shuffle(group)

batches = [[] for _ in range(N_BATCHES)]
for i, r in enumerate(sealed_rows): batches[i % N_BATCHES].append(r)
for i, r in enumerate(other_rows):  batches[i % N_BATCHES].append(r)
for b in batches: random.shuffle(b)   # sealed rows must not sit at the top of the file

os.makedirs("data/clean/batches", exist_ok=True)
COLS = ["mention_id", "span", "restatement", "source", "date", "myntra_flag", "item_text"]
for i, b in enumerate(batches, 1):
    with open(f"data/clean/batches/batch-{i:02d}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader(); w.writerows(b)
    n_sealed = sum(1 for r in b if r["mention_id"] in sealed)
    src = collections.Counter(r["source"][:6] for r in b)
    print(f"batch-{i:02d}: {len(b):3d} rows | sealed {n_sealed:2d} | {dict(src)}")

assert sum(len(b) for b in batches) == len(rows)
assert not os.path.exists("data/clean/batches/.sealed")   # never write a key here
print(f"\ntotal {len(rows)} rows across {N_BATCHES} batches; {len(sealed)} sealed, unmarked")
