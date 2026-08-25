"""Split a CSV into fixed-size batches for the Phase 2 filter subagent.

Why batches exist at all:
  Each batch goes to a subagent with a BLANK CONTEXT - no memory of any earlier
  batch. That is what stops the model drifting ("the last twenty were all size
  complaints, so this one probably is too") and it is what makes the run
  reproducible rather than a chain of guesses. A batch is therefore a unit of
  isolation, not just a convenience for file size.

Why the batches carry only id, text and (when available) context:
  The filter must be blind. Source, date, score, subreddit and rating all leak
  signal - an app-store review with 1 star reads as a complaint before a word
  of it is judged. The bake-off (analysis/bakeoff/review.md) was run on id and
  text alone; the full pass has to match that protocol or the bake-off result
  does not transfer to it.

  The `context` column is the one addition, and it leaks nothing: it holds the
  parent comment or post title from the same thread, which is what makes a
  reply saying "I wanted this one" judgeable at all. The rule instructs the
  filter to read it ONLY to resolve what "this" refers to - the verdict stays
  about the item's own text.

Why the rows are SHUFFLED before splitting:
  data/clean/corpus.csv is grouped by source. Split it as-is and batch 1 is all
  Apple reviews while batch 40 is all Reddit - so a per-batch pass rate says
  more about which source it landed on than about the rule. Shuffling makes the
  batches comparable to each other. The seed is fixed, so the split is the same
  every run and any batch can be regenerated exactly.

Why a manifest:
  Once ids are scattered across 100 files, "which batch held item X" becomes a
  question you cannot answer by looking. The manifest answers it, and records
  the settings the split was made under so a later re-run is verifiably the
  same split and not a similar-looking one.

Run:  python3 scripts/make_batches.py                      # defaults below
      python3 scripts/make_batches.py data/clean/screened.csv --size 50
      python3 scripts/make_batches.py --out data/clean/filter-batches --size 25
"""
import csv, json, random, sys, os, argparse, collections, datetime as dt

csv.field_size_limit(10**7)

# Columns the splitter will accept as the identifier, in order of preference.
# corpus.csv uses item_id; the reddit topic-screen output uses comment_id.
ID_CANDIDATES = ("item_id", "comment_id", "id")
SEED = 2026            # same value as make_sample.py - one seed for the project
MIN_LEN = 25           # under this there is nothing to judge; matches the bake-off


def pick_id_column(fieldnames):
    """Find the identifier column, or fail loudly rather than guess wrong."""
    for name in ID_CANDIDATES:
        if name in fieldnames:
            return name
    sys.exit(f"No id column found. Looked for {ID_CANDIDATES}, file has: {fieldnames}")


def main():
    ap = argparse.ArgumentParser(description="Split a CSV into blind batches for the Phase 2 filter.")
    ap.add_argument("input", nargs="?", default="data/clean/screened.csv",
                    help="input CSV (default: data/clean/screened.csv)")
    ap.add_argument("--out", default="data/clean/filter-batches", help="output directory")
    ap.add_argument("--size", type=int, default=50, help="rows per batch (default 50)")
    ap.add_argument("--min-len", type=int, default=MIN_LEN,
                    help=f"drop items shorter than this many characters (default {MIN_LEN})")
    args = ap.parse_args()

    if not os.path.exists(args.input):
        sys.exit(f"Input not found: {args.input}\n"
                 f"The topic screen has to run first - it produces this file.")

    with open(args.input, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        id_col = pick_id_column(reader.fieldnames or [])
        if "text" not in (reader.fieldnames or []):
            sys.exit(f"No 'text' column in {args.input}. Found: {reader.fieldnames}")
        rows = list(reader)

    # --- drop rows nothing can be judged from, and any duplicate id ---
    seen, kept = set(), []
    too_short = dupes = blank_id = 0
    for r in rows:
        rid, text = (r.get(id_col) or "").strip(), (r.get("text") or "").strip()
        if not rid:
            blank_id += 1
            continue
        if rid in seen:
            dupes += 1
            continue
        if len(text) < args.min_len:
            too_short += 1
            continue
        seen.add(rid)
        row = {"item_id": rid, "text": text}
        ctx = (r.get("context") or "").strip()
        if ctx:
            row["context"] = ctx
        kept.append(row)

    if not kept:
        sys.exit("Nothing left to batch after filtering. Check the input file.")

    # --- shuffle, then split (see docstring: source-grouped input makes
    #     unshuffled batches incomparable to one another) ---
    random.seed(SEED)
    random.shuffle(kept)

    os.makedirs(args.out, exist_ok=True)
    # Clear any previous split so a re-run with a different --size cannot leave
    # stale batch files behind that a glob would silently pick up.
    for stale in os.listdir(args.out):
        if stale.startswith("batch-") and stale.endswith(".csv"):
            os.remove(os.path.join(args.out, stale))

    # One header shape for every batch in the run, so a downstream reader never
    # has to sniff which columns a given file happens to have.
    has_context = any("context" in r for r in kept)
    cols = ["item_id", "text"] + (["context"] if has_context else [])
    if has_context:
        for r in kept:
            r.setdefault("context", "")

    batches = [kept[i:i + args.size] for i in range(0, len(kept), args.size)]
    width = max(3, len(str(len(batches))))     # zero-pad so shell globs sort right

    manifest = {
        "created": dt.datetime.now().isoformat(timespec="seconds"),
        "input": args.input,
        "id_column_in_input": id_col,
        "seed": SEED,
        "batch_size": args.size,
        "min_len": args.min_len,
        "columns": cols,
        "rows_in": len(rows),
        "rows_batched": len(kept),
        "dropped": {"too_short": too_short, "duplicate_id": dupes, "blank_id": blank_id},
        "batch_count": len(batches),
        "batches": {},
    }

    for n, batch in enumerate(batches, 1):
        name = f"batch-{n:0{width}d}.csv"
        with open(os.path.join(args.out, name), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(batch)
        manifest["batches"][name] = [r["item_id"] for r in batch]

    with open(os.path.join(args.out, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)

    print(f"read     {len(rows):,} rows from {args.input}")
    print(f"dropped  {too_short:,} too short (<{args.min_len} chars), "
          f"{dupes:,} duplicate ids, {blank_id:,} blank ids")
    print(f"batched  {len(kept):,} rows into {len(batches)} files of up to {args.size}")
    print(f"wrote    {args.out}/batch-{1:0{width}d}.csv ... "
          f"batch-{len(batches):0{width}d}.csv + manifest.json")
    print(f"\nEach batch carries: {', '.join(cols)}. The filter is blind by construction.")


if __name__ == "__main__":
    main()
