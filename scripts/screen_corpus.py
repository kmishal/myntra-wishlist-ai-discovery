"""Run the topic screen across the whole corpus.

What the topic screen is:
  A local keyword pass - no AI, no cost - that throws away items which are not
  about online fashion shopping at all. 46,589 items go in; the ones that
  mention a retailer by name, or describe the act of shopping online, come out.
  Everything else (kitchen knives, weather, unrelated subreddit chatter) is
  dropped before a single item is sent to a model.

THE ONE RULE THAT MATTERS:
  The screen selects on DOMAIN words - places you shop, acts of shopping. It
  NEVER selects on BLOCKER words - size, fit, price, quality, delivery. If it
  screened on blockers, the ranked driver table at the end of the project would
  just be a readout of this file's vocabulary: we would find size complaints
  because we searched for the word "size". The terms live in topic_terms.py and
  that rule is written there too.

Why bot text is removed here:
  7.1% of the Reddit pull is AutoModerator and moderator notices. None of it
  would have survived the screen anyway - bot text names no retailer - so
  removing it changes no finding. It changes the DENOMINATOR, which is the
  point: "X% of items" is only meaningful if the items were written by people.
  The removed rows are written out in full so the decision is auditable rather
  than something the reader has to take on trust.

What this script does NOT do:
  It does not drop short items. That is make_batches.py's job (MIN_LEN), so
  each script owns exactly one decision and either can be re-run alone.

Why the per-source survival rate is printed:
  If the screen keeps 90% of Reddit items and 2% of app-store reviews, the mix
  of the surviving corpus is different from the mix of the collected corpus.
  That is a limitation to declare in the write-up, not something to discover
  later. The numbers are printed so they can be quoted.

Run:  python3 scripts/screen_corpus.py
      python3 scripts/screen_corpus.py data/clean/corpus.csv --out data/clean/screened.csv
"""
import csv, sys, os, argparse, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from topic_terms import tier, is_boilerplate     # single source of truth for the text rules

csv.field_size_limit(10**7)


def pct(n, d):
    return f"{(100.0 * n / d):.1f}%" if d else "-"


def main():
    ap = argparse.ArgumentParser(description="Topic-screen the corpus down to online-shopping items.")
    ap.add_argument("input", nargs="?", default="data/clean/corpus.csv",
                    help="input CSV (default: data/clean/corpus.csv)")
    ap.add_argument("--out", default="data/clean/screened.csv", help="output CSV")
    args = ap.parse_args()

    if not os.path.exists(args.input):
        sys.exit(f"Input not found: {args.input}")

    with open(args.input, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        fields = list(reader.fieldnames or [])
        if "text" not in fields:
            sys.exit(f"No 'text' column in {args.input}. Found: {fields}")
        rows = list(reader)

    out_fields = fields + (["topic_tier"] if "topic_tier" not in fields else [])

    kept, boiler = [], []
    seen_in = collections.Counter()               # human items read, by source
    seen_out = collections.Counter()              # items kept, by source
    by_tier = collections.Counter()
    authors = set()

    for r in rows:
        src = r.get("source") or "unknown"
        if is_boilerplate(r.get("text")):
            boiler.append(r)
            continue
        seen_in[src] += 1
        t = tier(r.get("text") or "")
        if t is None:
            continue
        r["topic_tier"] = t
        kept.append(r)
        seen_out[src] += 1
        by_tier[t] += 1
        a = (r.get("author_hash") or "").strip()
        if a:
            authors.add(a)

    if not kept:
        sys.exit("The screen kept nothing. Check the input file and topic_terms.py.")

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=out_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(kept)

    if boiler:
        drop_path = os.path.join(os.path.dirname(args.out) or ".", "dropped-boilerplate.csv")
        with open(drop_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
            w.writeheader(); w.writerows(boiler)

    total = len(rows)
    human = total - len(boiler)
    print(f"read     {total:,} rows from {args.input}")
    print(f"removed  {len(boiler):,} bot/moderator notices ({pct(len(boiler), total)}) "
          f"-> {os.path.dirname(args.out) or '.'}/dropped-boilerplate.csv")
    print(f"HUMAN    {human:,} rows - this is the denominator to quote, not {total:,}")
    print(f"kept     {len(kept):,} ({pct(len(kept), human)} of human rows) - wrote {args.out}")
    print()
    print("by tier (why each item survived)")
    for t in ("retailer_named", "online_shopping"):
        print(f"  {t:<16} {by_tier[t]:>7,}  {pct(by_tier[t], len(kept)):>6} of kept")
    print()
    print("survival rate by source - if these differ a lot, the surviving")
    print("corpus has a different source mix than the collected one:")
    print(f"  {'source':<16} {'read':>8} {'kept':>8} {'kept %':>8} {'share of kept':>14}")
    for src, n_in in seen_in.most_common():
        print(f"  {src:<16} {n_in:>8,} {seen_out[src]:>8,} "
              f"{pct(seen_out[src], n_in):>8} {pct(seen_out[src], len(kept)):>14}")
    print()
    print(f"unique authors kept: {len(authors):,}")


if __name__ == "__main__":
    main()
