"""Measure what changing the relevance rule did.

The same items were judged twice: once under v0.1, once under v0.2. Same model,
same blind protocol, same batches - only the rule differs. So the difference in
counts is attributable to the rule and to nothing else, which is the only clean
way to answer "did you just move the goalposts until the number looked better?"

Reports:
  1. v0.1 vs v0.2 on the items judged under BOTH rules. This is the honest
     measure. Everything else is context.
  2. The CONTRADICTION CHECK. v0.2 only ever loosens: it admits categories v0.1
     excluded and removes none except non-fashion items. So an item passing
     under v0.1 and failing under v0.2 is either a non-fashion item (expected,
     and listed) or a genuine inconsistency (not expected, and worth reading
     before trusting the run).
  3. The `basis` distribution. `episode` alone reproduces v0.1's answer, so
     this shows exactly which of the new categories carried the change - and
     lets the final table be reported narrowly or broadly from one run.
  4. Rates by source, to see whether the 6.5x Reddit-vs-app-store gap measured
     under v0.1 survives the rule change or narrows.

Run:  python3 scripts/compare_rules.py
"""
import csv, glob, collections, math, os, sys

csv.field_size_limit(10**7)

V1_DIRS = ["data/clean/filter-results", "data/clean/reddit-results"]
V2_DIR  = "data/clean/filter-results-v2"
SCREENED = "data/clean/screened.csv"
BASES = ["episode", "anticipated", "pattern", "seeking", "reported", "advice"]


def load(pattern):
    """Read every result CSV under a glob into {item_id: row}."""
    out = {}
    for f in sorted(glob.glob(pattern)):
        for r in csv.DictReader(open(f, newline="", encoding="utf-8")):
            out[r["item_id"]] = r
    return out


def yes(row, col):
    return (row.get(col) or "").strip().lower() == "yes"


def wilson(k, n, z=1.96):
    """95% interval for a proportion - says whether a difference is likely real
    or just an artefact of which items happened to be sampled."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - m) / d, (c + m) / d)


def line(label, k, n):
    lo, hi = wilson(k, n)
    pct = 100 * k / n if n else 0
    return f"  {label:<28}{k:>5} / {n:<6}{pct:>7.2f}%   95% CI {100*lo:>5.1f}-{100*hi:.1f}%"


def main():
    v1 = {}
    for d in V1_DIRS:
        v1.update(load(os.path.join(d, "batch-*.csv")))
    v2 = load(os.path.join(V2_DIR, "batch-*.csv"))

    if not v2:
        sys.exit(f"no v0.2 results in {V2_DIR} yet - run the filter first")

    src = {}
    if os.path.exists(SCREENED):
        src = {r["item_id"]: r["source"]
               for r in csv.DictReader(open(SCREENED, newline="", encoding="utf-8"))}

    both = sorted(set(v1) & set(v2))
    print(f"v0.1 results: {len(v1):,} items")
    print(f"v0.2 results: {len(v2):,} items")
    print(f"judged under BOTH rules: {len(both):,} items\n")

    # --- 1. the honest comparison, on identical items -------------------
    print("=" * 72)
    print("1. SAME ITEMS, BOTH RULES - this is the measure that counts")
    print("=" * 72)
    if both:
        for col in ("strict", "inclusive"):
            print(line(f"v0.1 {col}", sum(yes(v1[i], col) for i in both), len(both)))
            print(line(f"v0.2 {col}", sum(yes(v2[i], col) for i in both), len(both)))
            print()
    else:
        print("  no overlap yet\n")

    # --- 2. contradiction check ----------------------------------------
    print("=" * 72)
    print("2. CONTRADICTION CHECK - v0.2 only loosens, except for non-fashion")
    print("=" * 72)
    lost = [i for i in both if yes(v1[i], "inclusive") and not yes(v2[i], "inclusive")]
    if not lost:
        print("  none - no item passed under v0.1 and failed under v0.2.\n")
    else:
        fashion_scope = [i for i in lost
                         if any(w in (v2[i].get("reason") or "").lower()
                                for w in ("fashion", "electronic", "applianc",
                                          "grocer", "home good", "not a garment"))]
        print(f"  {len(lost)} item(s) lost, of which {len(fashion_scope)} cite the")
        print(f"  fashion-only scope rule (expected) and {len(lost)-len(fashion_scope)} do not.\n")
        for i in lost:
            tag = "scope" if i in fashion_scope else "INVESTIGATE"
            print(f"    [{tag:<11}] {i}")
            print(f"                  v0.1: {v1[i].get('reason','')}")
            print(f"                  v0.2: {v2[i].get('reason','')}")
        print()

    # --- 3. what carried the change ------------------------------------
    print("=" * 72)
    print("3. BASIS DISTRIBUTION - which category carried the change")
    print("=" * 72)
    passes = [r for r in v2.values() if yes(r, "inclusive")]
    counts = collections.Counter((r.get("basis") or "none").strip().lower() for r in passes)
    total = len(passes)
    print(f"  {total:,} inclusive passes under v0.2\n")
    for b in BASES:
        n = counts.get(b, 0)
        share = f"{100*n/total:.1f}%" if total else "-"
        note = "  <- reproduces the v0.1 answer on its own" if b == "episode" else ""
        print(f"  {b:<14}{n:>6}{share:>9}{note}")
    stray = {k: v for k, v in counts.items() if k not in BASES and k != "none"}
    if stray:
        print(f"\n  UNEXPECTED basis values (not in the rule): {stray}")

    # --- 4. does the source gap survive --------------------------------
    if src:
        print("\n" + "=" * 72)
        print("4. BY SOURCE under v0.2 - does the 6.5x Reddit gap hold?")
        print("=" * 72)
        per = collections.defaultdict(lambda: [0, 0])
        for i, r in v2.items():
            s = src.get(i, "unknown")
            per[s][1] += 1
            if yes(r, "inclusive"):
                per[s][0] += 1
        for s, (k, n) in sorted(per.items(), key=lambda kv: -kv[1][1]):
            print(line(s, k, n))

    print("\n" + "=" * 72)
    print("FINAL TOTALS, whole corpus, v0.2")
    print("=" * 72)
    print(line("strict", sum(yes(r, "strict") for r in v2.values()), len(v2)))
    print(line("inclusive", sum(yes(r, "inclusive") for r in v2.values()), len(v2)))
    print("\nBoth the v0.1 and v0.2 counts get published. The gap between them is")
    print("a statement of how much the answer depended on where the line was drawn.")


if __name__ == "__main__":
    main()
