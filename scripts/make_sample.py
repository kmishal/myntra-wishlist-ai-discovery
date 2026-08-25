"""Build the 200-item sample for the Phase 2 model bake-off.

Why not a plain random 200:
  Phase 0 measured the relevant share at roughly 2-5%. A random 200 would
  contain about 4-10 relevant items — far too few to tell whether a model can
  spot hesitation. The sample is therefore two strata:

    A  120 items drawn at random, stratified by source and spread across the
       date range. Measures FALSE POSITIVES — does the model wave through
       delivery rants and app-crash complaints?

    B   80 items drawn from the topic screen (a comment that names a fashion
       retailer or talks about shopping online). Denser in real candidates.
       Measures the BOUNDARY JUDGEMENT — the thing the models actually differ on.

  The topic screen names domains, never blockers, for the reason set out in
  filter_reddit.py: selecting on "size" or "price" and then reporting that size
  and price dominate is handing back the search list as a finding.

The stratum label is written to a separate key file, NOT to the file the models
read. Neither model can tell which pool an item came from.

Run:  python3 scripts/make_sample.py
"""
import csv, random, re, collections

csv.field_size_limit(10**7)
random.seed(2026)                       # same sample every run, for both models

RETAILER = re.compile(r"\b(myntra|ajio|nykaa|flipkart|meesho|tatacliq|snapdeal|"
                      r"urbanic|shein|amazon fashion|newme|savana|libas|fabindia)\b", re.I)
SHOPPING = re.compile(r"\b(online shopping|shopping app|ordered online|bought online|"
                      r"order(ed)? (it|them|from)|add(ed)? to cart|wish ?list|"
                      r"saved? for later|shopping online|buy online)\b", re.I)

N_RANDOM, N_SCREENED = 120, 80
MIN_LEN = 25                            # under this there is nothing to judge

rows = [r for r in csv.DictReader(open("data/clean/corpus.csv", newline="", encoding="utf-8"))
        if int(r["text_len"]) >= MIN_LEN]

# --- stratum A: proportional by source, spread across the date range ---
by_source = collections.defaultdict(list)
for r in rows:
    by_source[r["source"]].append(r)

pool_a = []
for src, items in by_source.items():
    take = round(N_RANDOM * len(items) / len(rows))
    items = sorted(items, key=lambda r: r["date"])          # date order, then even stride
    step = max(1, len(items) // take)
    picked = items[::step][:take]
    pool_a.extend(picked)
    print(f"  A {src:18} {len(picked):4} of {take} target")

# --- stratum B: topic-screened, same proportional split ---
screened = [r for r in rows if RETAILER.search(r["text"]) or SHOPPING.search(r["text"])]
print(f"\ntopic screen keeps {len(screened):,} of {len(rows):,} = {len(screened)/len(rows)*100:.1f}%")

by_source_s = collections.defaultdict(list)
for r in screened:
    by_source_s[r["source"]].append(r)

taken_a = {r["item_id"] for r in pool_a}
pool_b = []
for src, items in by_source_s.items():
    take = round(N_SCREENED * len(items) / len(screened))
    items = [r for r in items if r["item_id"] not in taken_a]
    pool_b.extend(random.sample(items, min(take, len(items))))
    print(f"  B {src:18} {min(take, len(items)):4}")

sample = pool_a + pool_b
random.shuffle(sample)                  # so stratum is not guessable from row order

# what the models see: id and text only. No source, no date, no rating —
# nothing that lets a model infer the stratum or lean on metadata.
with open("data/clean/sample-200.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["item_id", "text"])
    w.writeheader()
    w.writerows({"item_id": r["item_id"], "text": r["text"]} for r in sample)

# what I keep: everything, plus the stratum label, for scoring afterwards
strata = {r["item_id"]: ("screened" if r in pool_b else "random") for r in sample}
with open("data/clean/sample-200-key.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["item_id", "stratum", "source", "channel",
                                      "date", "text_len", "myntra_flag", "source_url"])
    w.writeheader()
    for r in sample:
        w.writerow({k: r[k] for k in ("item_id", "source", "channel", "date",
                                      "text_len", "myntra_flag", "source_url")}
                   | {"stratum": strata[r["item_id"]]})

print(f"\nwrote {len(sample)} items -> data/clean/sample-200.csv (blind: id + text only)")
print(f"      key with strata     -> data/clean/sample-200-key.csv")
