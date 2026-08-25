# Behavioural segments — FROZEN 23 Aug 2026

Five, locked as `docs/open-decisions.md` C4. Kept in their own file so that anyone
assigning a segment can read the definitions without also reading the classifier's
procedure — the validation labeller needs the first and must not have the second.

Five, derived from what the coding sample showed people actually *doing* — not from
demographics, which the corpus does not reliably carry. Assign by behaviour described in
the mention. `unclear` is a legitimate answer and expected to be common.

| # | Segment | What they do | Example |
|---|---|---|---|
| 1 | **Price-watcher** | Saves the item and waits for a sale. Wishlist is a price-watch list. | `reddit-jiisfmr-m1` — *"these are on my wishlist, so will chk during the sale"* |
| 2 | **Researcher** | Will not buy until they have found evidence — reviews, swatches, comparisons, other people's photos. | `reddit-jmgls97-m1` — *"they do not have enough reviews, so I'm really skeptical"* |
| 3 | **Offline-verifier** | Resolves online uncertainty by going to a physical store, then buys wherever. | `reddit-mbam4g6-m1` — *"I buy online only but try in store"* |
| 4 | **Burned buyer** | A specific bad experience now governs their caution. Names what went wrong before. | `reddit-l6l5suy-m2` — *"I got many damaged pieces last year… I have stopped buying Shoes from Ajio"* |
| 5 | **Cooling browser** | Saves on impulse; the wanting fades before the buying. | `reddit-op2abaz-m1` — *"you wait a day or two and realize you didn't even need that product"* |

**These overlap by design.** A price-watcher can also be a researcher. Assign the
behaviour the *mention* describes, not the person you imagine behind it. If the mention
shows no behaviour, `unclear` — do not infer a segment from the driver, or segment and
driver stop being independent and the cross-tab becomes circular.

---

