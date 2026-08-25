"""Score the Phase 2 model bake-off.

Two models judged the same 200 items against the same written rule. This does
not decide which one is RIGHT — no hand labels exist yet. It finds where they
disagree, so a human reads 20-30 rows instead of 200.

Reports:
  1. Pass rates per model, under both the strict and the inclusive rule.
  2. Agreement rate, and where the disagreements sit.
  3. The direction of disagreement — is one model systematically looser?
  4. Pass rate split by stratum, which is the real signal: the screened
     stratum is where genuine candidates live, so a model that looks fine
     overall but misses everything there has failed the only test that matters.

Run:  python3 scripts/compare_bakeoff.py
"""
import csv, collections, sys

def load(path):
    try:
        rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
    except FileNotFoundError:
        sys.exit(f"missing {path} — has that model finished?")
    return {r["item_id"]: r for r in rows}

haiku  = load("analysis/bakeoff/haiku.csv")
sonnet = load("analysis/bakeoff/sonnet.csv")
key    = {r["item_id"]: r for r in csv.DictReader(
              open("data/clean/sample-200-key.csv", newline="", encoding="utf-8"))}
text   = {r["item_id"]: r["text"] for r in csv.DictReader(
              open("data/clean/sample-200.csv", newline="", encoding="utf-8"))}

ids = [i for i in text if i in haiku and i in sonnet]
print(f"scored {len(ids)} of {len(text)} items "
      f"(haiku returned {len(haiku)}, sonnet returned {len(sonnet)})\n")

def yes(row, col): return row[col].strip().lower().startswith("y")

print("CHECK 1 — pass rates")
print(f"{'':10} {'strict':>14} {'inclusive':>14}")
for name, m in (("haiku", haiku), ("sonnet", sonnet)):
    s = sum(yes(m[i], "strict") for i in ids)
    n = sum(yes(m[i], "inclusive") for i in ids)
    print(f"{name:10} {s:5} {s/len(ids)*100:6.1f}%   {n:5} {n/len(ids)*100:6.1f}%")

print("\nCHECK 2 — pass rate by stratum (screened = where real candidates live)")
for stratum in ("random", "screened"):
    sub = [i for i in ids if key[i]["stratum"] == stratum]
    print(f"  {stratum} (n={len(sub)})")
    for name, m in (("haiku", haiku), ("sonnet", sonnet)):
        s = sum(yes(m[i], "strict") for i in sub)
        n = sum(yes(m[i], "inclusive") for i in sub)
        print(f"    {name:8} strict {s:3} ({s/len(sub)*100:5.1f}%)   "
              f"inclusive {n:3} ({n/len(sub)*100:5.1f}%)")

print("\nCHECK 3 — agreement")
for col in ("strict", "inclusive"):
    agree = sum(yes(haiku[i], col) == yes(sonnet[i], col) for i in ids)
    h_only = [i for i in ids if yes(haiku[i], col) and not yes(sonnet[i], col)]
    s_only = [i for i in ids if yes(sonnet[i], col) and not yes(haiku[i], col)]
    print(f"  {col:10} agree {agree:3}/{len(ids)} = {agree/len(ids)*100:5.1f}%   "
          f"haiku-only yes: {len(h_only):3}   sonnet-only yes: {len(s_only):3}")

print("\nCHECK 4 — the disagreements, for reading by hand")
disagree = [i for i in ids
            if yes(haiku[i], "strict") != yes(sonnet[i], "strict")
            or yes(haiku[i], "inclusive") != yes(sonnet[i], "inclusive")]
print(f"  {len(disagree)} items differ on at least one rule\n")
with open("analysis/bakeoff/disagreements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["item_id", "stratum", "source", "text",
                                      "haiku_strict", "haiku_inclusive", "haiku_reason",
                                      "sonnet_strict", "sonnet_inclusive", "sonnet_reason",
                                      "source_url"])
    w.writeheader()
    for i in disagree:
        w.writerow({
            "item_id": i, "stratum": key[i]["stratum"], "source": key[i]["source"],
            "text": text[i],
            "haiku_strict": haiku[i]["strict"], "haiku_inclusive": haiku[i]["inclusive"],
            "haiku_reason": haiku[i]["reason"],
            "sonnet_strict": sonnet[i]["strict"], "sonnet_inclusive": sonnet[i]["inclusive"],
            "sonnet_reason": sonnet[i]["reason"],
            "source_url": key[i]["source_url"],
        })
print("  -> analysis/bakeoff/disagreements.csv")
