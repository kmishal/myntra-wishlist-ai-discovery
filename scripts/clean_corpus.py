"""Phase 1, stage 2 — clean.

Reads every file in data/raw/, merges them into one corpus with one shared set
of columns, and writes data/clean/corpus.csv.

Nothing here reads text for meaning. It deduplicates, normalises whitespace,
hashes author identities and tags rows. Deciding what a row *says* is Phase 2's
job and is done against a written relevance rule, not in here.

Decisions this script implements (locked 20 Aug 2026, see data/collection-notes.md):
  - No date cut. App-store reviews keep their full 2014-2026 history.
  - No per-author cap.
  - YouTube is not a source.
  - Myntra-first with a tagged secondary bucket: every row carries myntra_flag.

Run:  python3 scripts/clean_corpus.py
"""
import csv, glob, hashlib, html, json, os, re, sys, collections

csv.field_size_limit(10**7)
SALT = "myntra-casestudy-2026"          # same salt as collect_reddit_deep.py
FOCUS_SUBS = {"onlineshopping", "indiashopping", "indianfashionaddicts", "indianfashion"}

# Quarantined sources: collected on purpose, tagged so any count can be produced
# with and without them. r/IndianMakeupAddicts probed at 4.0% on-topic - above
# the collection bar - but it is BEAUTY, not fashion, so it shifts what the
# corpus is about. Tagging it here means the ranked table can be published both
# ways and the gap reported, rather than the decision being buried at collection.
BEAUTY_SUBS = {"indianmakeupaddicts", "indianskincareaddicts"}
OUT = "data/clean/corpus.csv"
REPORT = "data/clean/corpus-report.json"

COLUMNS = ["item_id", "source", "channel", "date", "author_hash", "text",
           "text_len", "rating", "score", "lang", "sort_used", "myntra_flag",
           "channel_tier", "context", "source_url"]

# `context` holds the parent comment or post title from the same Reddit thread.
# It exists because a reply saying "I've been eyeing this one" names its item
# somewhere else, and without the parent the item is unrecoverable. Written by
# collect_reddit_context.py; empty for every app-store row, which has no thread.


def h(value):
    """Stable 16-char hash of an author identity. Never reversible to a name."""
    if not value or value in ("[deleted]", "[removed]", "unknown"):
        return "unknown"
    return hashlib.sha256((SALT + value.lower()).encode()).hexdigest()[:16]


def norm(text):
    """Whitespace and HTML entities only. The wording itself is left alone —
    the classifier has to read what the person actually wrote."""
    text = html.unescape((text or "").replace("\0", ""))
    return re.sub(r"\s+", " ", text).strip()


def read_raw(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(l.replace("\0", "") for l in f))


def to_common(r, path):
    """Map one raw row onto the shared column set."""
    src = r.get("source", "")
    text = norm(r.get("text", ""))
    if src == "apple_app_store":
        title = norm(r.get("title", ""))
        if title and title.lower() not in text.lower():
            text = f"{title}. {text}" if text else title
        return {
            "item_id": f"apple-{r['review_id']}", "source": src,
            "channel": r.get("store", ""), "date": r.get("date", ""),
            "author_hash": h(r.get("source_url", "")),   # Apple's URL is the author page
            "text": text, "rating": r.get("rating", ""), "score": "",
            "lang": "", "sort_used": r.get("sort_used", ""),
            "myntra_flag": "myntra_app", "channel_tier": "app_store",
            "context": "", "source_url": r.get("source_url", ""),
        }
    if src == "google_play":
        return {
            "item_id": f"play-{r['review_id']}", "source": src,
            "channel": "play_in", "date": r.get("date", ""),
            # Play exposes no author name, but Google allows one review per
            # account per app - editing replaces it, it never adds a second.
            # So the review IS the author, and hashing the review URL gives the
            # same one-row-one-person identity Apple gets above. Hard-coding
            # "unknown" here collapsed 9,462 distinct reviewers onto one label.
            "author_hash": h(r.get("source_url", "") or f"play-{r['review_id']}"),
            "text": text, "rating": r.get("rating", ""),
            "score": r.get("thumbs_up", ""), "lang": r.get("lang", ""),
            "sort_used": r.get("sort_used", ""),
            "myntra_flag": "myntra_app", "channel_tier": "app_store",
            "context": "", "source_url": r.get("source_url", ""),
        }
    sub = r.get("subreddit", "")
    return {
        "item_id": f"reddit-{r['comment_id']}", "source": "reddit",
        "channel": sub, "date": r.get("date", ""),
        "author_hash": r.get("author_hash", "unknown"), "text": text,
        "rating": "", "score": r.get("score", ""), "lang": "",
        "sort_used": "archive_by_month",
        "myntra_flag": "myntra_mentioned" if re.search(r"myntra", text, re.I) else "general",
        "channel_tier": ("beauty_sub" if sub.lower() in BEAUTY_SUBS
                         else "focus_sub" if sub.lower() in FOCUS_SUBS
                         else "general_sub"),
        "context": norm(r.get("context", "")),
        "source_url": r.get("source_url", ""),
    }


if __name__ == "__main__":
    files = sorted(glob.glob("data/raw/*.csv"))
    if not files:
        sys.exit("no raw files found — run the collectors first")

    rows, per_file = [], {}
    for p in files:
        raw = read_raw(p)
        per_file[p] = len(raw)
        rows.extend(to_common(r, p) for r in raw)

    dropped = collections.Counter()
    seen_id, seen_text, kept = set(), {}, []
    by_id = {}                                    # item_id -> the row we kept
    for r in rows:
        if not r["text"]:
            dropped["empty_text"] += 1
            continue
        if not r["source_url"].startswith("http"):
            dropped["no_source_url"] += 1
            continue
        if r["item_id"] in seen_id:
            dropped["duplicate_id"] += 1          # same item pulled by two scripts
            # The context re-pull deliberately re-fetches comments already held.
            # Dropping the duplicate outright would throw away the only thing it
            # came for, so let it donate its context to the row already kept.
            first = by_id.get(r["item_id"])
            if first is not None and r.get("context") and not first.get("context"):
                first["context"] = r["context"]
                dropped["duplicate_donated_context"] += 1
            continue
        # cross-post / repost: identical text from the same known author, or any
        # identical text long enough that a coincidence is implausible.
        key = (r["author_hash"], r["text"])
        if (r["author_hash"] != "unknown" and key in seen_text) or \
           (len(r["text"]) > 100 and r["text"] in seen_text):
            dropped["duplicate_text"] += 1
            continue
        seen_id.add(r["item_id"])
        by_id[r["item_id"]] = r
        seen_text[key] = 1
        if len(r["text"]) > 100:
            seen_text[r["text"]] = 1
        r["text_len"] = len(r["text"])
        kept.append(r)

    os.makedirs("data/clean", exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(kept)

    by_source = collections.Counter(r["source"] for r in kept)
    spans = {}
    for s in by_source:
        d = sorted(r["date"] for r in kept if r["source"] == s and r["date"])
        spans[s] = [d[0], d[-1]]
    report = {
        "raw_rows_read": sum(per_file.values()),
        "per_raw_file": per_file,
        "dropped": dict(dropped),
        "kept": len(kept),
        "per_source": dict(by_source),
        "date_span": spans,
        "myntra_flag": dict(collections.Counter(r["myntra_flag"] for r in kept)),
        "channel_tier": dict(collections.Counter(r["channel_tier"] for r in kept)),
        "authors_known": len({r["author_hash"] for r in kept if r["author_hash"] != "unknown"}),
        "rows_under_15_chars": sum(1 for r in kept if r["text_len"] < 15),
        "reddit_rows_with_context": sum(1 for r in kept
                                        if r["source"] == "reddit" and r.get("context")),
        "median_text_len": sorted(r["text_len"] for r in kept)[len(kept) // 2],
    }
    with open(REPORT, "w") as f:
        json.dump(report, f, indent=2)

    print(json.dumps(report, indent=2))
    print(f"\nwrote {len(kept):,} rows -> {OUT}")
