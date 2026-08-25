"""Apple App Store review collector — public RSS feed (no key required).
Apple caps each feed at 10 pages x 50 = 500 per sort per country store, so we
sweep both useful sorts across several stores and dedupe."""
import csv, json, urllib.request, datetime as dt, time
from _safeout import safe_path

APP="907394059"
UA={"User-Agent":"myntra-pm-casestudy/0.1"}
SORTS=["mostHelpful","mostRecent"]
STORES=["in","us","gb","ae","sg","ca","au"]   # NRI-heavy stores carry Myntra too

def page(store,sort,p):
    url=f"https://itunes.apple.com/{store}/rss/customerreviews/page={p}/id={APP}/sortBy={sort}/json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=30) as r:
            return json.loads(r.read()).get("feed",{}).get("entry",[])
    except Exception:
        return []

path = safe_path(f"data/raw/apple_app_store-{dt.date.today()}.csv")  # check BEFORE collecting
rows,seen={},set()
out=[]
for store in STORES:
    for sort in SORTS:
        got=0
        for p in range(1,11):
            for e in page(store,sort,p):
                if "im:rating" not in e: continue
                rid=e["id"]["label"]
                if rid in seen: continue
                seen.add(rid); got+=1
                out.append({
                    "review_id":rid,"source":"apple_app_store",
                    "date":e["updated"]["label"][:10],
                    "rating":e["im:rating"]["label"],
                    "title":e["title"]["label"].replace("\n"," ").strip(),
                    "text":e["content"]["label"].replace("\n"," ").strip(),
                    "app_version":e.get("im:version",{}).get("label",""),
                    "sort_used":sort,"store":store,
                    "source_url":e["author"]["uri"]["label"],
                })
            time.sleep(0.4)
        print(f"  {store}/{sort}: +{got}",flush=True)

with open(path,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(f"\nwrote {len(out)} unique reviews -> {path}")
