"""Apply the TOPIC filter to the raw Reddit pull — locally, on disk.

Why this is a separate script from the collector:
  The rule below is the thing most likely to need changing. Keeping it here
  means we can widen or narrow it and re-run in seconds, against data already
  collected, instead of re-querying an archive that throttles.

Why these terms and not others:
  TOPIC terms name the DOMAIN — a retailer, or the act of shopping online.
  They select what a comment is ABOUT. They do not name a blocker, so the
  drivers still have to be discovered by reading (spec §1, architecture
  decision 2). Terms like "size chart" or "fabric quality" are deliberately
  NOT here: collecting on those and then reporting that size and fabric
  dominate would just hand back the search list as a finding.

Usage:  python3 scripts/filter_reddit.py [raw_csv]
"""
import csv, re, sys, os, datetime as dt
from collections import Counter
csv.field_size_limit(10**7)

RETAILER = re.compile(r"\b(myntra|ajio|nykaa|flipkart|meesho|tatacliq|snapdeal|"
                      r"urbanic|shein|amazon fashion|newme|savana|libas|fabindia)\b", re.I)
SHOPPING = re.compile(r"\b(online shopping|shopping app|ordered online|bought online|"
                      r"order(ed)? (it|them|from)|add(ed)? to cart|wish ?list|"
                      r"saved? for later|shopping online|buy online)\b", re.I)

def main(raw):
    rows=list(csv.DictReader(open(raw,newline="",encoding="utf-8",errors="replace")))
    n=len(rows)
    tier1=[r for r in rows if RETAILER.search(r["text"])]
    tier2=[r for r in rows if r not in tier1 and SHOPPING.search(r["text"])]
    keep=tier1+tier2

    os.makedirs("data/clean",exist_ok=True)
    out=f"data/clean/reddit-topic-{dt.date.today()}.csv"
    with open(out,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys())+["topic_tier"])
        w.writeheader()
        for r in tier1: w.writerow({**r,"topic_tier":"retailer_named"})
        for r in tier2: w.writerow({**r,"topic_tier":"online_shopping"})

    print(f"raw comments            {n:7}")
    print(f"  retailer named        {len(tier1):7}  {len(tier1)/n*100:5.2f}%")
    print(f"  online-shopping talk  {len(tier2):7}  {len(tier2)/n*100:5.2f}%")
    print(f"  KEPT                  {len(keep):7}  {len(keep)/n*100:5.2f}%")
    print(f"\nunique authors kept     {len({r['author_hash'] for r in keep if r['author_hash']!='unknown'}):7}")
    print("\nby subreddit:")
    c=Counter(r["subreddit"] for r in keep)
    for s,k in c.most_common():
        tot=sum(1 for r in rows if r["subreddit"]==s)
        print(f"  {s:24}{k:5} / {tot:6}  {k/tot*100:5.2f}%")
    print(f"\n-> {out}")

if __name__=="__main__":
    main(sys.argv[1] if len(sys.argv)>1 else f"data/raw/reddit-raw-{dt.date.today()}.csv")
