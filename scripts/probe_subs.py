"""Measure the yield of candidate subreddits before collecting any of them.

Why probe at all:
  A deep pull is hours of unattended API calls and a permanent addition to the
  corpus. Phase 0 established the discipline: sample a subreddit cheaply, ask
  what share of it is on-topic, and only collect the ones that pay. The six
  general subs it tested returned 13 relevant comments from 6,110 pulled and
  were dropped on that evidence rather than on taste.

What "yield" means here:
  Share of sampled comments that survive the topic screen (topic_terms.py) -
  i.e. name a retailer or describe buying online. No AI, no cost. That is the
  same gate the real corpus passes through, so it is the right proxy for how
  much of a subreddit would actually reach the filter.

  Multiply that by the measured filter rate to get the number that matters:
  mentions per 1,000 comments pulled. The Reddit filter rate measured across
  all 529 screened Reddit items is 8.7% inclusive - set below and easy to
  update if it moves.

Why known subreddits are included:
  IndianFashionAddicts, Indiashopping and OnlineShopping are already collected
  and their real survival rates are known (2.3%, 5.9%, 8.9%). Probing them
  alongside the candidates calibrates the probe: if it reproduces those three,
  its numbers for the unknown subs can be trusted. If it doesn't, the probe is
  wrong and nothing it says about the candidates means anything.

A subreddit that returns nothing may not exist, may be private, or may simply
be quiet in the sampled months. The probe reports which, as far as it can tell.

Run:  python3 scripts/probe_subs.py
"""
import json, re, time, urllib.parse, urllib.request, os, sys, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from topic_terms import tier, is_boilerplate

API = "https://arctic-shift.photon-reddit.com/api/comments/search"
UA = {"User-Agent": "myntra-pm-casestudy/0.1 (research)"}
PACE = 4                      # seconds between calls - be a good citizen
FILTER_RATE = 0.087           # measured: 46 inclusive of 529 screened reddit items

# Three months spread across the window, not three consecutive ones - a single
# quarter can be distorted by one sale season or one viral thread.
WINDOWS = [("2024-03-01", "2024-04-01"),
           ("2025-07-01", "2025-08-01"),
           ("2026-04-01", "2026-05-01")]

CANDIDATES = [
    # --- calibration: already collected, real survival rate known ---
    ("IndianFashionAddicts", "calibration (known 2.3%)"),
    ("Indiashopping",        "calibration (known 5.9%)"),
    ("OnlineShopping",       "calibration (known 8.9%)"),
    # --- ROUND 2: deals and offers - see DEAL_SUBS note below ---
    ("IndiaDeals",        "DEAL - wishlist->discount mechanism"),
    ("DesiDeals",         "DEAL - wishlist->discount mechanism"),
    ("IndianFrugal",      "DEAL - wishlist->discount mechanism"),
    ("Frugal_Indians",    "DEAL - wishlist->discount mechanism"),
    ("frugalmalefashion", "DEAL - fashion x deals intersection"),
    # --- ROUND 2: Indian shopping ---
    ("OnlineShoppingIndia", "indian shopping"),
    ("Amazon_India",        "indian shopping"),
    # --- ROUND 2: Indian fashion adjacent ---
    ("IndianEthnicWear",     "indian fashion adjacent"),
    ("Sarees",               "indian fashion adjacent"),
    ("IndiaThrift",          "indian fashion adjacent"),
    ("IndianMakeupAddicts",  "indian fashion adjacent"),
    # --- ROUND 2: already in corpus, at the margin ---
    ("IndianSkincareAddicts", "in corpus (known 1.0%)"),
    ("TwoXIndia",             "in corpus (known 0.6%)"),
    # --- ROUND 2: general Indian social, high volume ---
    ("indiasocial",     "general indian social"),
    ("AskIndianWomen",  "general indian social"),
    ("ABCDesis",        "general indian social"),
]

# Deal subs are collected under quarantine, not excluded (plan Step 0). The risk
# is narrow and specific: in a deals sub, price is the room's subject, not a
# finding, so those items must never enter the main ranked table untagged.
#
# What decides whether a deal sub is worth collecting at all is NOT its on-topic
# rate - it is whether people narrate their own saved items or whether the sub is
# just bots posting offer links. So for these subs only, count how many on-topic
# hits carry explicit PRIOR DESIRE language.
#
# Note this vocabulary names no blocker - no size, price, fit or quality. It
# describes wanting something and waiting, which is the inclusion criterion, not
# a driver we intend to rank.
DESIRE = re.compile(r"\b(wish ?list|wishlisted|been eyeing|eyeing (this|it)|"
                    r"saved (it|this)|in my cart|added to cart|been wanting|"
                    r"waiting for (a |the )?sale|finally (on sale|dropped)|"
                    r"had (it|this) saved|been meaning to (buy|get|order))\b", re.I)


def get(params, tries=3):
    url = API + "?" + urllib.parse.urlencode(params)
    wait = 8
    for _ in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                d = json.loads(r.read())
            if d.get("data") is not None:
                return d["data"], "ok"
        except Exception as e:
            err = str(e)[:60]
        else:
            err = str(d.get("error", ""))[:60]
        time.sleep(wait); wait = min(wait * 2, 40)
    return None, err


def main():
    os.makedirs("research/probe-raw", exist_ok=True)
    out = open("research/probe-raw/sub-yield.jsonl", "w", encoding="utf-8")
    results = []

    print(f"probing {len(CANDIDATES)} subreddits x {len(WINDOWS)} months, "
          f"{PACE}s apart\n", flush=True)

    for sub, note in CANDIDATES:
        pulled = kept = bot = desire = 0
        errs = []
        for after, before in WINDOWS:
            rows, status = get({"subreddit": sub, "after": after,
                                "before": before, "limit": 100})
            time.sleep(PACE)
            if rows is None:
                errs.append(status); continue
            for r in rows:
                t = r.get("body") or ""
                pulled += 1
                if is_boilerplate(t):
                    bot += 1
                    continue
                if tier(t):
                    kept += 1
                    if DESIRE.search(t):
                        desire += 1
                    out.write(json.dumps({"sub": sub, "id": r.get("id"),
                                          "text": t[:400]}) + "\n")
        human = pulled - bot
        rate = (kept / human) if human else 0.0
        results.append((sub, note, pulled, human, kept, rate, desire))
        flag = "  <- NOTHING RETURNED" if pulled == 0 else ""
        extra = f"  desire-language {desire}" if note.startswith("DEAL") else ""
        print(f"  {sub:<22} pulled {pulled:>4}  human {human:>4}  "
              f"on-topic {kept:>3}  = {100*rate:>5.1f}%{extra}{flag}", flush=True)
        if errs:
            print(f"      errors: {errs[:2]}", flush=True)
    out.close()

    print("\n" + "=" * 76)
    print("RANKED BY YIELD - and what it means per 1,000 comments pulled")
    print(f"(mentions = on-topic rate x {100*FILTER_RATE:.1f}% measured filter rate)\n")
    print(f"  {'subreddit':<22}{'on-topic':>9}{'mentions/1k':>13}   note")
    for sub, note, pulled, human, kept, rate, desire in sorted(results, key=lambda r: -r[5]):
        if pulled == 0:
            print(f"  {sub:<22}{'-':>9}{'-':>13}   no data - absent, private, or quiet")
            continue
        print(f"  {sub:<22}{100*rate:>8.1f}%{1000*rate*FILTER_RATE:>13.0f}   {note}")

    deals = [r for r in results if r[1].startswith("DEAL") and r[2] > 0]
    if deals:
        print("\nDEAL SUBS - the number that actually decides these")
        print("On-topic rate is not the test. The test is whether people narrate")
        print("their own saved items, or whether the sub is bots posting offers.\n")
        print(f"  {'subreddit':<22}{'on-topic':>9}{'w/ prior-desire':>17}")
        for sub, note, pulled, human, kept, rate, desire in deals:
            share = f"{desire}/{kept}" if kept else "-"
            print(f"  {sub:<22}{kept:>9}{share:>17}")
        print("\nA deal sub with on-topic hits but near-zero desire language is an")
        print("offer feed, not a source of hesitation. Read the samples before")
        print("collecting any of them.")

    print("\nPhase 0 drew its line between 1.2% and 0.4% on-topic. Anything under")
    print("~1% was dropped then and should be dropped now, for the same reason:")
    print("the storage and the collection time buy almost nothing.")
    print("\nCheck the three calibration subs first. If the probe does not roughly")
    print("reproduce 2.3% / 5.9% / 8.9%, its candidate numbers are not trustworthy.")


if __name__ == "__main__":
    main()
