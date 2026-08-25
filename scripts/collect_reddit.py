"""Reddit collector via Arctic Shift (open archive; Reddit's own API has required
approval since Nov 2025 — see architecture.md §10 data access rule).

TWO CHANGES from the earlier version, both deliberate:

1. NO server-side text search. Full-text `body=` queries are the expensive
   operation on their server and were failing constantly even at 15s pacing.
   Plain "give me this subreddit's comments in this window" is cheap and has
   worked every time. So we pull broadly and filter locally (filter_reddit.py).

2. Because we pull EVERYTHING in a window, the corpus is no longer selected by
   our own keywords. The topic filter is applied afterwards, on disk, where the
   rule is written down and can be changed without re-collecting. This is what
   spec §1 wants — drivers derived from the data, not planted in the query.

Sampled QUARTERLY across the date range rather than sequentially, because a
sequential pull returns two days of a busy subreddit, not three years.
"""
import json, time, urllib.parse, urllib.request, os, csv, hashlib, datetime as dt
from _safeout import safe_path

API="https://arctic-shift.photon-reddit.com/api/comments/search"
UA={"User-Agent":"myntra-pm-casestudy/0.1 (research)"}
PACE=4                       # cheap query type; 3s worked earlier, 4s for headroom
SALT="myntra-casestudy-2026" # pseudonymises authors; never publish beside the hashes

SUBS=["IndianFashionAddicts","IndianFashion","TwoXIndia","india","IndianTeenagers",
      "bangalore","mumbai","delhi","IndianStreetwear","IndiaShopping",
      "onlineshopping","AskIndia","IndianSkincareAddicts"]

def quarters(start=2023, end_y=2026, end_q=3):
    out=[]
    for y in range(start, end_y+1):
        for q in range(1,5):
            if y==end_y and q>end_q: break
            out.append((f"{y}-{3*q-2:02d}-01", f"{y}-{3*q+1:02d}-01" if q<4 else f"{y+1}-01-01"))
    return out

def author_hash(a):
    """B5 (per-author cap) needs identity; B6 says don't store usernames."""
    if not a or a in ("[deleted]","[removed]"): return "unknown"
    return hashlib.sha256((SALT+a.lower()).encode()).hexdigest()[:16]

def get(params, tries=4):
    url=API+"?"+urllib.parse.urlencode(params); wait=10; err=""
    for _ in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=90) as r:
                d=json.loads(r.read())
            if d.get("data") is not None: return d["data"]
            err=d.get("error","")
        except Exception as e: err=str(e)
        time.sleep(wait); wait=min(wait*2,60)
    return None

if __name__=="__main__":
    os.makedirs("data/raw",exist_ok=True)
    path=safe_path(f"data/raw/reddit-raw-{dt.date.today()}.csv")   # checked before collecting
    qs=quarters()
    print(f"{len(SUBS)} subreddits x {len(qs)} quarters = {len(SUBS)*len(qs)} queries\n",flush=True)
    f=open(path,"w",newline="",encoding="utf-8")
    w=csv.DictWriter(f,fieldnames=["comment_id","source","subreddit","date","author_hash",
                                   "text","score","source_url"])
    w.writeheader()
    seen=set(); total=0; failed=0
    for sub in SUBS:
        got=0
        for after,before in qs:
            rows=get({"subreddit":sub,"after":after,"before":before,"limit":100})
            if rows is None:
                failed+=1; time.sleep(PACE); continue
            for c in rows:
                b=(c.get("body") or "").strip(); cid=c.get("id","")
                if b in ("[removed]","[deleted]","") or len(b)<15 or cid in seen: continue
                seen.add(cid); got+=1; total+=1
                w.writerow({"comment_id":cid,"source":"reddit",
                            "subreddit":c.get("subreddit",""),
                            "date":dt.datetime.utcfromtimestamp(c["created_utc"]).strftime("%Y-%m-%d"),
                            "author_hash":author_hash(c.get("author")),
                            "text":b.replace("\n"," "),"score":c.get("score",""),
                            "source_url":"https://reddit.com"+(c.get("permalink") or "")})
            f.flush(); time.sleep(PACE)
        print(f"  r/{sub:24} +{got:6}   (total {total}, {failed} failed queries)",flush=True)
    f.close()
    print(f"\nDONE — {total} comments, {failed} failed queries -> {path}",flush=True)
