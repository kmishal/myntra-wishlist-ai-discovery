# Collection notes — Phase 1

Written before the deck's method section, so the method section can quote this file rather than reconstruct it. Everything here is what the collection scripts actually did, not what the plan hoped they would do.

**Run date:** 20 Aug 2026 · **Corpus:** 46,589 items · **Sources:** 3 (YouTube dropped, see below)

---

## 1. Decisions locked before cleaning

| Decision | Locked as | Consequence |
|---|---|---|
| Date range | **No cut.** App-store history kept in full (Aug 2014 – Aug 2026); Reddit is Jan 2023 – Aug 2026 because the archive pull covered that window | More data, and the long high-value app-store reviews survive; the four sources no longer share one window, so any time-trend claim has to be made per source |
| YouTube | **Dropped for this pass.** It needs a Google API key that has not been created | One of the four planned Track A sources is absent. Declared as a limitation, not quietly omitted |
| Per-author cap | **No cap.** One person writing five comments contributes five mentions | Simpler, and nothing is silently discarded; a prolific poster can over-weight a driver. Author counts are still reported alongside mention counts, so the effect stays visible |
| Language | Hinglish included (open-decisions B2) | Google Play pulled in both `en` and `hi` |
| Myntra-only vs wider | **Myntra-first with a tagged secondary bucket** (open-decisions B3). Every row carries `myntra_flag` | Myntra claims and wider fashion-e-commerce claims stay separable; the exact reported mix is a Phase 5 call |

---

## 2. What was collected, and how

No keyword search was used at collection time on any source. Nothing was queried for "wishlist", "size", "price" or any other driver word. **Drivers have to be found by reading the text, not requested in the query** — a keyword-selected corpus would have returned the drivers we already assumed and called it a finding.

| Source | Method | Selection | Sorts used | Rows |
|---|---|---|---|---|
| Reddit | Arctic Shift open archive (`/api/comments/search`), whole months pulled per subreddit, 2023-01 to 2026-08 | 4 focus subreddits + 9 general subreddits from the Phase 0 sweep | chronological (`asc`) | 32,564 |
| Google Play | `google_play_scraper` against the public review endpoint for `com.myntra.android`, country `in` | all reviews reachable through the endpoint | `MOST_RELEVANT` + `RATING`, langs `en` + `hi` | 9,462 |
| Apple App Store | Public RSS customer-review feed, app id `907394059` | 7 country stores (in, us, gb, ae, sg, ca, au) | `mostHelpful` + `mostRecent` | 4,563 |
| YouTube | — | **not collected** | — | 0 |

**Sort order is stated deliberately.** Phase 0 measured that recency-sorted app-store reviews have a median length of 24 characters and helpfulness-sorted ones 1,050. A source judged on the wrong sort looks worthless when it isn't.

**Subreddits.** Focus (22,556 rows): r/IndianFashionAddicts, r/IndianFashion, r/Indiashopping, r/OnlineShopping. General (10,008 rows): r/india, r/AskIndia, r/TwoXIndia, r/IndianTeenagers, r/bangalore, r/mumbai, r/delhi, r/IndianStreetWear, r/IndianSkincareAddicts. Phase 0 measured the general subreddits at 0.08–0.42% relevant yield against 1.2–8.9% for the focus subreddits. They are kept but tagged `channel_tier`, so Phase 2 can report its pass rate with and without them.

---

## 3. Cleaning

`scripts/clean_corpus.py` — reads `data/raw/*.csv`, writes `data/clean/corpus.csv`. Raw files are never edited (architecture decision 5).

| Step | Rows |
|---|---|
| Read from raw | 52,248 |
| Dropped — empty text | 2 |
| Dropped — same item pulled twice (the two Reddit pulls overlap on four subreddits) | 1,174 |
| Dropped — duplicate text (same author reposting, or identical text over 100 characters) | 4,483 |
| **Kept** | **46,589** |

Also done: HTML entities decoded, whitespace collapsed, NUL bytes stripped. **Wording is left exactly as written** — no lowercasing, no spelling correction, no emoji stripping. The classifier has to read what the person actually wrote.

**Author identities are hashed**, never stored. Reddit usernames and Apple author-page URLs are salted and hashed to a 16-character code; 21,818 distinct authors are identifiable as *distinct* without being identifiable as *people*.

**Correction, 23 Aug 2026 — Google Play author identity.** The original run hard-coded `author_hash = unknown` on all 9,462 Play rows, on the reasoning that Play exposes no author name. That was wrong in effect: Google allows **one review per account per app** — editing replaces the existing review, it never adds a second — so each Play row is a distinct person, and one label made 9,462 reviewers look like one prolific author. `scripts/clean_corpus.py` now hashes the review URL for Play, exactly as it already did for Apple.

`data/clean/corpus.csv` was **not** regenerated. Re-running the cleaner would rebuild the corpus that `screened.csv` and all 116 filter batches were cut from, invalidating a completed classification pass to change a label. The relabel was applied downstream instead, to `data/clean/relevant.csv` and `data/clean/filter-merged.csv`, using the same salt and hash function. Effect on the published figures: distinct authors behind the 251 strict mentions rises 182 → **201**, and behind the 333 inclusive mentions 231 → **272**. No mention was added, removed or re-judged.

One knock-on, checked and closed: the `unknown` label also exempted Play rows from same-author text deduplication ([`clean_corpus.py`](../scripts/clean_corpus.py) dedupe step), leaving 1,042 repeated Play texts in the corpus. All are one-word reviews — "good" (284), "nice" (191), "ok" (48) — and two different people both writing "good" are two genuine rows, not a duplicate. **Zero** duplicate texts appear among the 41 Play rows that passed the Phase 2 filter, so no published number is affected.

**Nothing was dropped for being short.** 2,574 rows are under 15 characters ("Nice app"). Removing them here would be a relevance judgement made silently in a cleaning script; it belongs in Phase 2's written relevance rule where it can be stated and defended.

---

## 4. Gate result — passed

`scripts/gate_phase1.py`, run 20 Aug 2026:

- **source_url present on every row:** 0 missing. PASS
- **source_url reachable:** 8 sampled per source, 24 total, all resolved. PASS
- **Duplicate long texts remaining:** 0. PASS
- **Per-source mix:** Reddit 69.9%, Google Play 20.3%, Apple App Store 9.8%

---

## 5. Limitations to carry into the deck

1. **Reddit is 69.9% of the corpus.** Any driver that is disproportionately a Reddit way of talking will look larger than it is. Every finding gets a per-source breakdown for this reason.
2. **YouTube is missing** — one of four planned sources, absent for an access reason, not a data reason.
3. **The date windows differ by source.** Reddit covers 3.5 years, the app stores 12. Time trends can only be stated within a source.
4. **No per-author cap.** A prolific poster can carry several mentions. Author counts are reported next to mention counts everywhere so the reader can see it.
5. **Google Play author identity is inferred, not collected.** Play publishes no author name, so each Play review is treated as its own author — sound because Google permits one review per account per app. It cannot detect one person reviewing from two accounts, and a Play reviewer who also posts on Reddit counts as two people.
6. **Corpus size is not a claim.** 46,589 items is what the sources returned, not a sample designed to represent Myntra's user base. Every published share uses the relevant-mention denominator, never the corpus size.

---

## 6. Correction, 24 Aug 2026 — the corpus was re-collected, and §3 predates it

**Everything in §3 and §4 above describes the first Phase 1 run and is left standing as the
record of it. It is no longer the corpus every published figure rests on.**

After the Phase 2 gate flagged Reddit volume as the binding constraint (only ~546 Reddit
items had survived the topic screen, against a plan wanting ~300 relevant mentions), Reddit
was re-collected from additional subreddits. Two further pulls were added —
`reddit-beauty-2026-08-21.csv` (14,647 rows) and `reddit-context-2026-08-21.csv` (25,037
rows) — and the cleaner was re-run over all six raw files.

**The figures that now stand**, from `data/clean/corpus-report.json` and verified against
the files on disk:

| | First run (§3) | **Current, after re-collection** |
|---|---|---|
| Raw rows read | 52,248 | **91,932** |
| Kept after dedupe | 46,589 | **60,820** |
| Bot / moderator rows excluded at screen | 2,316 | **2,367** |
| **Human items — the corpus denominator** | 44,273 | **58,453** |
| Survived the topic screen | 5,754 | **5,854** |
| Source mix | Reddit 69.9% · Play 20.3% · Apple 9.8% | **Reddit 76.9% · Play 15.6% · Apple 7.5%** |

Apple (4,563) and Google Play (9,462) were not re-collected and are unchanged. The whole
increase is Reddit, which is the source that actually carries pre-purchase hesitation — so
the shift in mix is a deliberate consequence of the gate decision, not drift.

**One gap, stated rather than rounded away.** 5,854 items survived the topic screen but
5,754 were written into filter batches, and every one of those 5,754 was judged against both
relevance rules. The 100 items lost at the batching step break down as Google Play 35,
Reddit 34, Apple 31 — spread evenly across sources, so not a systematic exclusion of any one
kind of item, but a real 1.7% gap in coverage.

**Unchanged by any of this:** 251 strict / 333 inclusive relevant items, 435 mentions from
293 items and 237 distinct people. Those were extracted from the re-collected corpus and are
the figures used throughout the analysis.
