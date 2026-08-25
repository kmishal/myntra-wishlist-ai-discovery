"""Phase 0 probe — a SMALL paced sweep. Not a Phase 1 collector.
15 queries, 30s apart, progress printed on every line."""
import json, time, urllib.parse, urllib.request, os
API="https://arctic-shift.photon-reddit.com/api/comments/search"
UA={"User-Agent":"myntra-pm-casestudy/0.1 (phase-0 probe)"}

SUBS=["IndianFashionAddicts","IndianFashion","TwoXIndia"]
TERMS=["wishlist","size chart","didn't buy","tried it in store","photos"]

def get(params,tries=4):
    url=API+"?"+urllib.parse.urlencode(params); wait=20; err=""
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=120) as r:
                d=json.loads(r.read())
            if d.get("data") is not None: return d["data"],"ok"
            err=d.get("error","")
        except Exception as e: err=str(e)
        print(f"      retry {n+1}/{tries} in {wait}s ({err[:45]})",flush=True)
        time.sleep(wait); wait=min(wait*2,120)
    return None,err[:45]

os.makedirs("research/probe-raw",exist_ok=True)
out=open("research/probe-raw/sweep.jsonl","w"); i=0
for sub in SUBS:
    for term in TERMS:
        i+=1
        print(f"[{i}/15] r/{sub} ~ '{term}'",flush=True)
        rows,status=get({"subreddit":sub,"body":term,"after":"2024-01-01","limit":100})
        if rows is None:
            print(f"      FAILED ({status})",flush=True); continue
        n=0
        for c in rows:
            b=(c.get("body") or "").strip()
            if b in ("[removed]","[deleted]",""): continue
            c["_term"]=term; out.write(json.dumps(c)+"\n"); out.flush(); n+=1
        print(f"      {n} usable",flush=True)
        time.sleep(30)
out.close()
print("DONE total:",sum(1 for _ in open("research/probe-raw/sweep.jsonl")),flush=True)
