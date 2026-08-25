"""Re-pull the four paying subreddits, this time keeping thread context.

WHAT THIS IS NOT:
  It is not a corpus expansion. Same four subreddits, same window (2023-01 to
  2026-08), same pagination as collect_reddit_deep.py. Every comment it fetches
  is already in the corpus and will be deduplicated away by clean_corpus.py.
  Volume does not change. Do not read a bigger raw file as more data.

WHY IT EXISTS:
  collect_reddit_deep.py discards `parent_id` and `link_id`. Reddit comments are
  replies, so a comment can say "I've been eyeing this one for weeks" where
  "this" was named by somebody else, in a comment we never collected. Under the
  relevance rule that item is unjudgeable and gets marked no - not because the
  hesitation is absent but because the item is unrecoverable. Two such rejections
  are documented in analysis/rule-gaps.md and there are certainly more we cannot
  see. Because the ids were never saved, the parents cannot be looked up after
  the fact. Hence a re-pull.

WHAT IT ADDS:
  A `context` column holding the parent comment's text, or the post's title and
  body when the comment is top-level. The relevance rule (section 4) tells the
  filter to read it ONLY to resolve what "this" refers to - the verdict stays
  about the item's own text, so the unit of analysis does not change.

TWO PASSES:
  1. Re-walk the subreddits month by month, recording parent_id and link_id.
  2. Fetch the parents and posts we do not already hold, by id, and attach them.

Run:  python3 scripts/collect_reddit_context.py
      python3 scripts/collect_reddit_context.py --limit-months 2   # smoke test
"""
import json, time, urllib.parse, urllib.request, os, csv, hashlib, sys
import datetime as dt
from _safeout import safe_path

API = "https://arctic-shift.photon-reddit.com"
UA = {"User-Agent": "myntra-pm-casestudy/0.1 (research)"}
PACE = 4                       # seconds between calls, same as the first pull
SALT = "myntra-casestudy-2026" # same salt - author hashes must stay comparable
PAGES_PER_MONTH = 5
ID_CHUNK = 50                  # ids per by-id request

SUBS = ["OnlineShopping", "IndiaShopping", "IndianFashionAddicts", "IndianFashion"]

COLUMNS = ["comment_id", "source", "subreddit", "date", "author_hash", "text",
           "score", "source_url", "parent_id", "link_id", "context"]


def months(y0=2023, m0=1, y1=2026, m1=8):
    out = []; y, m = y0, m0
    while (y, m) <= (y1, m1):
        ny, nm = (y + 1, 1) if m == 12 else (y, m + 1)
        out.append((f"{y}-{m:02d}-01", f"{ny}-{nm:02d}-01")); y, m = ny, nm
    return out


def author_hash(a):
    if not a or a in ("[deleted]", "[removed]"):
        return "unknown"
    return hashlib.sha256((SALT + a.lower()).encode()).hexdigest()[:16]


def get(path, params, tries=4):
    url = API + path + "?" + urllib.parse.urlencode(params)
    wait = 10
    for _ in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                d = json.loads(r.read())
            if d.get("data") is not None:
                return d["data"]
        except Exception:
            pass
        time.sleep(wait); wait = min(wait * 2, 60)
    return None


def clean(t):
    return (t or "").replace("\n", " ").strip()


def pass_one(ms):
    """Walk the subreddits month by month. Returns the comment rows."""
    rows, seen = [], set()
    for sub in SUBS:
        got = 0
        for after, before in ms:
            cursor = after
            for _ in range(PAGES_PER_MONTH):
                batch = get("/api/comments/search",
                            {"subreddit": sub, "after": cursor, "before": before,
                             "limit": 100, "sort": "asc"})
                if not batch:
                    time.sleep(PACE); break
                for c in batch:
                    body = clean(c.get("body")); cid = c.get("id", "")
                    if body in ("[removed]", "[deleted]", "") or len(body) < 15 or cid in seen:
                        continue
                    seen.add(cid); got += 1
                    rows.append({
                        "comment_id": cid, "source": "reddit",
                        "subreddit": c.get("subreddit", ""),
                        "date": dt.datetime.utcfromtimestamp(c["created_utc"]).strftime("%Y-%m-%d"),
                        "author_hash": author_hash(c.get("author")),
                        "text": body, "score": c.get("score", ""),
                        "source_url": "https://reddit.com" + (c.get("permalink") or ""),
                        "parent_id": c.get("parent_id", ""),
                        "link_id": c.get("link_id", ""),
                        "context": "",
                    })
                cursor = dt.datetime.utcfromtimestamp(batch[-1]["created_utc"] + 1).strftime("%Y-%m-%dT%H:%M:%S")
                time.sleep(PACE)
        print(f"  r/{sub:<24} +{got:>6}  (running total {len(rows):,})", flush=True)
    return rows


def fetch_by_id(path, ids, key_fn):
    """Fetch a set of ids in chunks. Returns {id: text}."""
    out, ids = {}, sorted(ids)
    for i in range(0, len(ids), ID_CHUNK):
        chunk = ids[i:i + ID_CHUNK]
        data = get(path, {"ids": ",".join(chunk)})
        if data:
            for d in data:
                t = key_fn(d)
                if t:
                    out[d.get("id", "")] = t
        if i % (ID_CHUNK * 20) == 0:
            print(f"    {min(i + ID_CHUNK, len(ids)):>6,} / {len(ids):,}", flush=True)
        time.sleep(PACE)
    return out


def pass_two(rows):
    """Attach parent comment text, or post title+body for top-level comments."""
    have = {r["comment_id"] for r in rows}
    want_comments, want_posts = set(), set()
    for r in rows:
        pid = r["parent_id"]
        if pid.startswith("t1_"):
            bare = pid[3:]
            if bare not in have:
                want_comments.add(bare)
        elif pid.startswith("t3_"):
            want_posts.add(pid[3:])

    print(f"\npass 2: {len(want_comments):,} parent comments, "
          f"{len(want_posts):,} posts to fetch", flush=True)

    parents = fetch_by_id("/api/comments/ids", want_comments,
                          lambda d: clean(d.get("body")))
    posts = fetch_by_id("/api/posts/ids", want_posts,
                        lambda d: clean((d.get("title") or "") + ". " + (d.get("selftext") or "")))

    local = {r["comment_id"]: r["text"] for r in rows}
    filled = 0
    for r in rows:
        pid = r["parent_id"]; bare = pid[3:] if len(pid) > 3 else ""
        ctx = ""
        if pid.startswith("t1_"):
            ctx = local.get(bare) or parents.get(bare, "")
        elif pid.startswith("t3_"):
            ctx = posts.get(bare, "")
        if ctx:
            r["context"] = ctx[:1500]     # enough to resolve a reference, not a thread dump
            filled += 1
    return filled


if __name__ == "__main__":
    ms = months()
    if "--subs" in sys.argv:
        SUBS = sys.argv[sys.argv.index("--subs") + 1].split(",")
        print(f"SUBS OVERRIDE: {SUBS}\n")
    if "--out" in sys.argv:
        OUT_OVERRIDE = sys.argv[sys.argv.index("--out") + 1]
    else:
        OUT_OVERRIDE = None
    if "--limit-months" in sys.argv:
        n = int(sys.argv[sys.argv.index("--limit-months") + 1])
        ms = ms[-n:]
        print(f"SMOKE TEST: last {n} month(s) only\n")

    os.makedirs("data/raw", exist_ok=True)
    path = safe_path(OUT_OVERRIDE or f"data/raw/reddit-context-{dt.date.today()}.csv")

    print(f"pass 1: {len(SUBS)} subs x {len(ms)} months x {PAGES_PER_MONTH} pages, "
          f"{PACE}s apart\n", flush=True)
    rows = pass_one(ms)
    if not rows:
        sys.exit("pass 1 returned nothing - check the API before going further")

    filled = pass_two(rows)

    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader(); w.writerows(rows)

    top = sum(1 for r in rows if r["parent_id"].startswith("t3_"))
    print(f"\nDONE -> {path}")
    print(f"  comments      {len(rows):,}")
    print(f"  top-level     {top:,} (context = the post)")
    print(f"  replies       {len(rows)-top:,} (context = the parent comment)")
    print(f"  with context  {filled:,} ({100*filled/len(rows):.1f}%)")
    print(f"\nThese comments are already in the corpus. clean_corpus.py will")
    print(f"deduplicate them on item_id - the contribution is the context column,")
    print(f"not new rows. Check corpus-report.json: duplicate_id should rise by")
    print(f"roughly {len(rows):,} and the kept total should barely move.")
