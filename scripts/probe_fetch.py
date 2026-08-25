"""Phase 0 probe only — pulls a sample of comments from Arctic Shift (the open
Reddit archive) so they can be READ BY HAND. Not the Phase 1 collector."""
import json, time, urllib.parse, urllib.request, sys, datetime as dt

API = "https://arctic-shift.photon-reddit.com/api/comments/search"
UA  = {"User-Agent": "myntra-pm-casestudy/0.1 (phase-0 probe)"}

def get(params, tries=6):
    url = API + "?" + urllib.parse.urlencode(params)
    wait = 4
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                d = json.loads(r.read())
            if d.get("data") is not None:
                return d["data"]
            err = d.get("error", "")
        except Exception as e:
            err = str(e)
        print(f"    retry {n+1}/{tries} after {wait}s ({err[:60]})", flush=True)
        time.sleep(wait); wait = min(wait * 2, 60)
    return []

def pull(sub, after, want):
    """Page forward through a subreddit, oldest-first, until `want` comments."""
    out, cursor = [], after
    while len(out) < want:
        batch = get({"subreddit": sub, "after": cursor, "limit": 100, "sort": "asc"})
        if not batch:
            break
        out.extend(batch)
        cursor = dt.datetime.utcfromtimestamp(batch[-1]["created_utc"] + 1).strftime("%Y-%m-%dT%H:%M:%S")
        print(f"    +{len(batch)} (total {len(out)})", flush=True)
        time.sleep(3)                      # be a good citizen
    return out[:want]

if __name__ == "__main__":
    subs  = sys.argv[1].split(",")
    after = sys.argv[2] if len(sys.argv) > 2 else "2025-01-01"
    want  = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    for s in subs:
        print(f"r/{s} ...", flush=True)
        rows = pull(s, after, want)
        if not rows:
            print("    nothing returned — subreddit may not exist or is empty\n", flush=True); continue
        with open(f"research/probe-raw/reddit-{s}.jsonl", "w") as f:
            for c in rows:
                f.write(json.dumps(c) + "\n")
        span = [dt.datetime.utcfromtimestamp(c["created_utc"]).strftime("%Y-%m-%d") for c in rows]
        print(f"    saved {len(rows)}  ({min(span)} -> {max(span)})\n", flush=True)
