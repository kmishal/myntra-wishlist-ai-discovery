"""Deep Reddit pull — the four subreddits that actually pay out.

Phase 0 measured yields on an unbiased quarterly sample of 13 subreddits:
  OnlineShopping 8.94% | IndiaShopping 6.87% | IndianFashion 1.28%
  IndianFashionAddicts 1.23% | the six general subs 0.08-0.42%
The general subs returned 13 relevant comments from 6,110 pulled. Dropped.

Still no server-side text search and still no driver keywords: we pull whole
months and filter locally (filter_reddit.py), so the drivers stay something
the data has to be read for, not something the query asked for.
"""
import json, time, urllib.parse, urllib.request, os, csv, hashlib, datetime as dt
from _safeout import safe_path

API="https://arctic-shift.photon-reddit.com/api/comments/search"
UA={"User-Agent":"myntra-pm-casestudy/0.1 (research)"}
PACE=4
SALT="myntra-casestudy-2026"
PAGES_PER_MONTH=5                      # 100 rows each; paginate by advancing `after`

SUBS=["OnlineShopping","IndiaShopping","IndianFashionAddicts","IndianFashion"]

def months(y0=2023,m0=1,y1=2026,m1=8):
    out=[];y,m=y0,m0
    while (y,m)<=(y1,m1):
        ny,nm=(y+1,1) if m==12 else (y,m+1)
        out.append((f"{y}-{m:02d}-01",f"{ny}-{nm:02d}-01")); y,m=ny,nm
    return out

def author_hash(a):
    if not a or a in ("[deleted]","[removed]"): return "unknown"
    return hashlib.sha256((SALT+a.lower()).encode()).hexdigest()[:16]

def get(params,tries=4):
    url=API+"?"+urllib.parse.urlencode(params); wait=10
    for _ in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=90) as r:
                d=json.loads(r.read())
            if d.get("data") is not None: return d["data"]
        except Exception: pass
        time.sleep(wait); wait=min(wait*2,60)
    return None

if __name__=="__main__":
    os.makedirs("data/raw",exist_ok=True)
    path=safe_path(f"data/raw/reddit-deep-{dt.date.today()}.csv")
    ms=months()
    print(f"{len(SUBS)} subs x {len(ms)} months x {PAGES_PER_MONTH} pages "
          f"= up to {len(SUBS)*len(ms)*PAGES_PER_MONTH} queries\n",flush=True)
    f=open(path,"w",newline="",encoding="utf-8")
    w=csv.DictWriter(f,fieldnames=["comment_id","source","subreddit","date",
                                   "author_hash","text","score","source_url"])
    w.writeheader(); seen=set(); total=0; failed=0
    for sub in SUBS:
        got=0
        for after,before in ms:
            cursor=after
            for _ in range(PAGES_PER_MONTH):
                rows=get({"subreddit":sub,"after":cursor,"before":before,
                          "limit":100,"sort":"asc"})
                if not rows:
                    if rows is None: failed+=1
                    time.sleep(PACE); break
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
                cursor=dt.datetime.utcfromtimestamp(rows[-1]["created_utc"]+1).strftime("%Y-%m-%dT%H:%M:%S")
                f.flush(); time.sleep(PACE)
        print(f"  r/{sub:24} +{got:6}  (total {total}, {failed} failed)",flush=True)
    f.close()
    print(f"\nDONE — {total} comments, {failed} failed -> {path}",flush=True)
