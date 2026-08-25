# Validation set — labelling notes

Independent hand-labelling of the 100-row validation set, done against
`analysis/codebook.md` (frozen 23 Aug 2026) and `analysis/segments.md` only.
No other project file was read. This is the answer key the classifier is scored against.

n = 100 mentions. Sources: Apple App Store, Google Play, Reddit. Dates 2019-09 to 2026-08.

---

## Driver distribution

| Driver | Count |
|---|---|
| 6 Quality & durability doubt | 14 |
| 10 Not enough trustworthy information | 13 |
| 5 Availability gap | 12 |
| 12 Return safety net unreliable | 10 |
| 2 Appearance-on-me uncertainty | 9 |
| 7 Waiting for a better price | 8 |
| 11 Fulfilment track record | 8 |
| `other` | 7 |
| 8 Value doubt | 4 |
| 1 Size & fit uncertainty | 3 |
| 3 Listing can't be trusted | 3 |
| 4 Authenticity doubt | 3 |
| 13 Assortment mismatch | 3 |
| 14 Desire faded / wrong moment | 2 |
| 9 Affordability | 1 |

`other` rate: **7%** — under the codebook's ~10% diagnostic threshold, but see criticism 4:
four of the seven are the same missing thing.

## Severity distribution

| Level | Count |
|---|---|
| `not_stated` | 92 |
| delayed | 7 |
| dropped | 1 |
| diverted | 0 |

**`not_stated` rate: 92%.**

The seven `delayed` are `reddit-j2qvfuy-m1`, `reddit-jaqx5tu-m1`, `reddit-jufpwbd-m1`,
`reddit-kbiubbc-m1`, `reddit-mgofksq-m2`, `reddit-nfelye8-m4`, `reddit-nj4yf4m-m3` —
five of them driver 7, which is a delay by definition. The single `dropped` is
`reddit-kfyv1as-m1` ("I've stopped buying lip products from cheaper brands").
**Zero diverted in 100 rows.**

## Confidence distribution

| Level | Count |
|---|---|
| high | 48 |
| medium | 35 |
| low | 17 |

## Category distribution

| Category | Count |
|---|---|
| beauty | 43 |
| unclear | 36 |
| fashion | 21 |
| both | 0 |

**Only 21 rows are fashion.** If this set is representative of the 435-mention corpus,
the fashion-only subset lands near 90 mentions, well under the ~200 the codebook's
decision 1 names as the floor for a segment x driver percentage breakdown.

## Other fields

- `segment`: unclear 90, Researcher (2) 4, Offline-verifier (3) 3, Price-watcher (1) 2, Burned buyer (4) 1, Cooling browser (5) 0.
- `is_workaround`: yes 11, no 89.

---

## Rows I found genuinely hard

| mention_id | Between | Why |
|---|---|---|
| `apple-11294015434-m1` | 11 vs 3 | "Wrong product was delivered which did not match the image" is both drivers in one sentence. |
| `apple-12668955996-m1` | 12 vs other | Help centre unreachable, but no return mentioned; 12 names customer care only in a returns context. |
| `apple-14285835496-m1` | 2 vs other | Can't tell if a perfume suits her. Driver 2 is explicitly visual. Went `other`. |
| `play-366b17b1-...-m1` | 3 vs 6 | "quality of certain products differs from the pictures" — quality word, listing comparison. |
| `play-5b4101c3-...-m1` | 4 vs 6 | "fake products or low quality products" names both outright. |
| `play-ce59a931-...-m2` | 6 vs 8 | "with such price you cannot have a very good quality" — a quality verdict that is really a price verdict. |
| `play-e321356b-...-m1` | 11 vs other | "service quality can be inconsistent" names no failure at all. |
| `reddit-j2iiswb-m2` | 2 vs 3 | Swatch brighter online than on her skin — misleading swatch, or her colouring. |
| `reddit-jaio8z3-m1` | 6 vs 10 | Bare question "Is the quality good?" |
| `reddit-jar7jns-m1` | 2 vs 10 | Will the jewellery pieces look good together — appearance, but not about her body. |
| `reddit-jier0wy-m1` | 5 vs 13 | "Didn't find the exact one." |
| `reddit-jubisdb-m2` | 10 vs 4 | "not heard of this brand" — thin information, or a trust doubt. |
| `reddit-k7cf9cf-m1` | 13 vs other | "The design of these shoes is kinda ugly" — one item, and 13 is a range-level driver. |
| `reddit-kbou89f-m1` | 10 vs other | Span is "Happened to me in a Nykaa store" and carries almost no content on its own. |
| `reddit-kt3wicf-m1` | 2 vs 10 | Not enough swatches on her skin tone — an information gap about her own colouring. |
| `reddit-kxoents-m1` | 2 vs 13 | "No foundation shades work without mixing" — her undertone, or the range. |
| `reddit-l6v25wu-m2` | 6 vs other | "way more pigmented, so save it for occasions" reads as a usage tip, not a blocker. |
| `reddit-mikghiw-m2` | 7 vs 14 | Event deadline versus waiting for a sale. |
| `reddit-ml3b894-m2` | 6 vs 10 | "idk bout quality" — uncertainty, not a verdict. |
| `reddit-mvf48wo-m2` | 6 vs 1 | Shoe comfort is both a make problem and a fit problem. |
| `reddit-nfelye8-m4` | 14, delayed vs not_stated | The codebook calls Delayed-on-14 suspicious; the text says "m fine to wait". |
| `reddit-nj4yf4m-m4` | 2 vs 10 | "idk if this color story will be useful for you." |
| `reddit-nk4li2p-m1` | 6 vs 10 | A reformulation known to irritate — formula problem, or the reformulation-information case 10 names. |
| `reddit-ogpl548-m1` | 6 vs 13, and severity | The restatement says she switched pencils; the span does not. |
| `reddit-p10l1cm-m1` | 5 vs 13 | "Couldn't find the design i was looking for." |

25 of 100 were close calls. The 17 marked `low` are a subset of these.

---

## Where the codebook felt wrong

### 1. The severity ladder does not work on this data, and 92% `not_stated` is the proof

Zero Diverted. One Dropped. Seven Delayed, five of which are driver 7, where the delay is
the definition of the driver rather than an observation. Strip driver 7 out and the ladder
produced **three usable data points in 100 mentions**.

The codebook already saw this coming — the "severity gaps" section says twelve of the
forty-two slots are empty. What it did not do is act on it. The consequence: any Phase 5
output that ranks drivers by severity is ranking on an 8% base with no Diverted arm at all,
which is not a ranking, it is noise with a table around it. `docs/open-decisions.md` C1's
fallback — drop severity, rank on volume — is the honest call and this set says take it now.

A secondary point: severity is not really a property of a *mention*. It is a property of a
*shopping episode*, and this corpus is made of fragments of episodes. Asking a one-sentence
review span what happened to the purchase will return "it doesn't say" almost every time,
because a person writing a review is not narrating a funnel.

### 2. The 6 vs 10 boundary is missing, and it is the single biggest source of disagreement

The codebook separates a quality **verdict** (6, "doubts the item is well made") from thin
**information** (10, "the information available is thin, absent"). It has no rule for the
most common shape in this set: quality **uncertainty**. "Is the quality good?"
(`reddit-jaio8z3-m1`), "I haven't used Nykaa nailpaints so idk bout quality"
(`reddit-ml3b894-m2`), "Theatre shoes can be hit or mit" (`reddit-mvf48wo-m2`). Both driver
definitions claim these and neither excludes them — 6's "what doesn't count" list does not
mention 10 at all, and 10's list only rules out information that is *wrong*.

Drivers 6 and 10 are my two largest buckets, 27 rows between them. If the split between them
is undefined, roughly a quarter of the corpus has no reproducible label. This needed the same
mechanical tiebreaker treatment that 7 vs 8 got. Suggested rule, in the same style: *a stated
verdict about how the item performs is 6; an open question or a stated absence of knowledge is 10.*

### 3. The 7 vs 8 tiebreaker over-fires

The rule is "if the text mentions waiting, a sale, a discount, a coupon or a price drop **in
any form**, the driver is 7." Applied literally, `reddit-kofuzi6-m1` — "Yeah, but they go on
discounts very often" — becomes driver 7 even though nobody waits for anything; it is an
observation about a brand's pricing pattern. The mechanical rule was written to stop 7 leaking
into 8 and it now leaks 8 into 7 in the other direction. Driver 7 is out-of-bounds and driver 8
is in-bounds, so every misfire moves a solvable problem into the "nothing we can do" column —
which is the one direction of error the brief cannot afford.

Narrow it: the mention of a sale must attach to *this buyer's own purchase timing*, not to the
market in general.

### 4. There is a missing driver, and `other` is hiding it

Four of my seven `other`s are the same thing: retailer service that is not fulfilment and not
returns. `apple-12668955996-m1` (help centre useless), `play-e321356b-...-m1` (inconsistent
service), `reddit-kst79ao-m4` (store staff pestering), `reddit-m0f8vr7-m1` (store staff treat
her as a thief, won't let her touch testers). The last two are offline-store experience, which
the corpus clearly contains and the codebook does not model anywhere.

The 7% `other` rate passes the codebook's own ~10% checkpoint, so this would sail through the
gate undetected. **A pass on the `other` rate is not the same as `other` being heterogeneous.**
The checkpoint should test the composition of `other`, not just its size.

Two smaller gaps in the same family:
- **Non-visual "will this suit me"** — `apple-14285835496-m1`, a perfume she can't judge.
  Driver 2 is explicitly restricted to skin, undertone, colouring and body, so scent, texture
  and finish have nowhere to go.
- **Single-item aesthetic rejection** — `reddit-k7cf9cf-m1`, "the design of these shoes is kinda
  ugly." Driver 13 is defined at range level ("nothing in the range"), driver 2 is about their
  own colouring. Neither fits one item being ugly.

### 5. `is_workaround` is a field with no definition

It appears in the fields table with a nine-word gloss and is referenced twice in the C1 note,
and that is the entire specification. I had to invent the boundary myself: I counted altering a
garment, mixing two products, couriering a return yourself, checking swatches in a store, and
chasing an item across physical shops; I did not count re-applying a product that fades, or
exchanging for another size through the normal process. Another labeller would draw that line
somewhere else and the field would not reconcile. Eleven rows carry `yes`, so it is not a
rounding error.

### 6. The codebook does not say how to handle advice

A large share of the Reddit rows are one person advising another — "Wait for the sale",
"I'd suggest you go to a nykaa offline store". The severity ladder is written as *what happened
to the purchase*, which presumes a first-person narrator. The codebook's own examples code
advice as Delayed (`reddit-jaqxh7t-m1`) and Diverted (`reddit-jmh4d3h-m1`) without ever saying
that advice counts. I followed that precedent, but it is precedent, not rule. The same problem
hits `segment`: I refused to assign Price-watcher to someone telling *another person* to wait,
which is a defensible call and an equally defensible opposite call.

### 7. "No real example anywhere in all 435 mentions" is being used as two different instructions

For some levels it means "this is evidentially absent, do not infer it" (fine). For driver 14's
Delayed it escalates to "treat a Delayed here as suspicious". `reddit-nfelye8-m4` says "m fine
to wait" in plain words and is unambiguously driver 14 postponed. If the warning makes a
labeller downgrade text that states an outcome outright, the codebook has built a rule that
suppresses evidence in order to protect a prior. Prevalence priors should not override an
explicit quote.

### 8. The `restatement` column asserts outcomes the `span` does not contain

`reddit-ogpl548-m1`: the span is "i tried a couple of sharpeners. nothing worked"; the
restatement adds "so she switched to a different pencil" — a Diverted that exists nowhere in
the quoted text. `reddit-kbou89f-m1` is worse: the span, "Happened to me in a Nykaa store", is
essentially contentless and the restatement carries the whole meaning. I labelled severity
strictly from the span, so every `severity_quote` is a verbatim substring of the span. If the
classifier reads restatements, it will produce severity labels that cannot be quoted, and the
two label sets will disagree for reasons that have nothing to do with the codebook.

### 9. Driver 12 has quietly become "anything about returns", including the money

Return fees (`play-064cf7c1-...-m1`), penalties for returning too often
(`play-7b18e815-...-m4`) and buyer-paid return shipping (`reddit-jameto7-m2`) all landed in 12,
which is defined as the *safety net being unreliable* and flagged in-bounds as "policy and
process, no discounting required". Charging for returns is a pricing decision, not a process
one, and it sits closer to the out-of-bounds price family. 12 is my fourth-largest driver at
10 rows; three of them are this shape. Worth deciding deliberately rather than by drift.

### 10. `category` is undefined for retailer-level mentions

The instruction is to judge category off what the mention is about, not the retailer. Roughly
a third of this set is about the retailer — returns, wrong deliveries, help centres — and
names no product at all. Those all became `unclear`, which is why `unclear` (36) outnumbers
`fashion` (21). That is not a labelling failure, it is the field having no defined value for
the most common mention shape. If Phase 5 needs a fashion-only headline, it should decide now
whether a Myntra fulfilment complaint counts as fashion by platform, or as unclear by content.
