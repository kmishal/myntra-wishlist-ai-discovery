"""Phase 1 gate check (implementation.md, Phase 1).

Three things have to be true before Phase 2 starts:
  1. Every row has a working source_url — traceability is a spec §3 requirement.
  2. Per-source counts are recorded, so the deck can state its own mix.
  3. Deduping removed what it should have and nothing it shouldn't.

Check 1 is the expensive one, so it samples: URL *presence* is checked on all
rows, URL *reachability* on a random sample per source. Prints a verdict.

Run:  python3 scripts/gate_phase1.py [sample_per_source]
"""
import csv, collections, random, sys, urllib.request

csv.field_size_limit(10**7)
UA = {"User-Agent": "myntra-pm-casestudy/0.1 (research)"}
CORPUS = "data/clean/corpus.csv"
random.seed(7)                                  # same sample every run


def reachable(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="GET")
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status < 400
    except Exception as e:
        return f"FAIL {type(e).__name__}"


rows = list(csv.DictReader(open(CORPUS, newline="", encoding="utf-8")))
n_sample = int(sys.argv[1]) if len(sys.argv) > 1 else 8
by_source = collections.Counter(r["source"] for r in rows)

print(f"corpus: {len(rows):,} rows\n")
print("CHECK 2 — per-source mix")
for s, c in by_source.most_common():
    print(f"  {s:18} {c:7,}  {c / len(rows) * 100:5.1f}%")
top = by_source.most_common(1)[0]
print(f"  -> largest source is {top[1] / len(rows) * 100:.1f}% of the corpus"
      f"{'  ** declare as a limitation **' if top[1] / len(rows) > 0.6 else ''}\n")

print("CHECK 1a — source_url present on every row")
missing = [r for r in rows if not r["source_url"].startswith("http")]
print(f"  missing: {len(missing)}  -> {'PASS' if not missing else 'FAIL'}\n")

print(f"CHECK 1b — source_url reachable ({n_sample} sampled per source)")
fails = 0
for s in by_source:
    pool = [r for r in rows if r["source"] == s]
    for r in random.sample(pool, min(n_sample, len(pool))):
        ok = reachable(r["source_url"])
        if ok is not True:
            fails += 1
            print(f"  {s}: {ok}  {r['source_url'][:90]}")
    print(f"  {s}: {n_sample} sampled")
print(f"  -> {'PASS' if fails == 0 else f'{fails} unreachable — investigate before Phase 2'}\n")

print("CHECK 3 — duplicate text still in the corpus (should be near zero for long text)")
long_text = collections.Counter(r["text"] for r in rows if len(r["text"]) > 100)
dupes = sum(c - 1 for c in long_text.values() if c > 1)
print(f"  repeated long texts remaining: {dupes}")
short = sum(1 for r in rows if int(r["text_len"]) < 15)
print(f"  rows under 15 chars (drive-by ratings, kept for Phase 2 to rule on): {short:,}")
