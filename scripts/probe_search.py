"""Phase 0 probe — keyword search across a subreddit via Arctic Shift."""
import json, time, urllib.parse, urllib.request, sys, datetime as dt
API="https://arctic-shift.photon-reddit.com/api/comments/search"
UA={"User-Agent":"myntra-pm-casestudy/0.1 (phase-0 probe)"}

def get(params,tries=8):
    url=API+"?"+urllib.parse.urlencode(params); wait=5
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=120) as r:
                d=json.loads(r.read())
            if d.get("data") is not None: return d["data"]
            err=d.get("error","")
        except Exception as e: err=str(e)
        time.sleep(wait); wait=min(wait*2,90)
    print(f"    gave up: {err[:70]}",flush=True); return []

if __name__=="__main__":
    sub,term=sys.argv[1],sys.argv[2]
    after=sys.argv[3] if len(sys.argv)>3 else "2024-01-01"
    print(f"r/{sub}  body~'{term}'  since {after}",flush=True)
    rows=get({"subreddit":sub,"body":term,"after":after,"limit":100})
    print(f"    {len(rows)} hits",flush=True)
    if rows:
        with open(f"research/probe-raw/search-{sub}-{term.replace(' ','_')}.jsonl","w") as f:
            for c in rows: f.write(json.dumps(c)+"\n")
        sp=[dt.datetime.utcfromtimestamp(c["created_utc"]).strftime("%Y-%m-%d") for c in rows]
        print(f"    {min(sp)} -> {max(sp)}",flush=True)
