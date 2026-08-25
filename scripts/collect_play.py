"""Google Play review collector. Public unauthenticated endpoint; no official
third-party API exists (architecture.md §10, data access rule, 20 Aug 2026).
Writes straight to data/raw/ and never edits it again (Phase 1 discipline)."""
import csv, sys, datetime as dt
from _safeout import safe_path
from google_play_scraper import reviews, Sort

APP = "com.myntra.android"

def collect(target, lang, country, sort, tag):
    got, token, out = 0, None, []
    while got < target:
        batch, token = reviews(APP, lang=lang, country=country, sort=sort,
                               count=min(200, target - got), continuation_token=token)
        if not batch:
            break
        out.extend(batch); got = len(out)
        print(f"    {tag}: {got}/{target}", flush=True)
        if token is None:
            print(f"    {tag}: exhausted at {got}", flush=True); break
    return out

if __name__ == "__main__":
    target = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    path = safe_path(f"data/raw/google_play-{dt.date.today()}.csv")  # check BEFORE collecting
    rows, seen = [], set()
    for sort, tag in [(Sort.MOST_RELEVANT, "relevant"), (Sort.RATING, "rating")]:
        for lang in ["en", "hi"]:                     # Hinglish per open-decisions B2
            for r in collect(target, lang, "in", sort, f"{tag}/{lang}"):
                if r["reviewId"] in seen:
                    continue
                seen.add(r["reviewId"])
                rows.append({
                    "review_id":  r["reviewId"],
                    "source":     "google_play",
                    "date":       r["at"].strftime("%Y-%m-%d"),
                    "rating":     r["score"],
                    "text":       (r["content"] or "").replace("\n", " ").strip(),
                    "thumbs_up":  r.get("thumbsUpCount", 0),
                    "app_version": r.get("appVersion") or "",
                    "sort_used":  tag,
                    "lang":       lang,
                    "source_url": f"https://play.google.com/store/apps/details?id={APP}&reviewId={r['reviewId']}",
                })
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(f"\nwrote {len(rows)} unique reviews -> {path}")
