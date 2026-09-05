# Edge cases — WhatsApp Fit Watch prototype

Every state the happy path does not cover, and what the shopper should see in each.

**Reads alongside:** `architecture.md` (the design these states test) · `implementation-plan.md` Phase 7 (the sweep that walks this file top to bottom).

**How to use this file:** the **Built?** column is filled in during Phase 7. A row is either reachable by clicking in the prototype, or explicitly marked out of scope with a reason. There is no third option.

---

## Why this file is long

A feature that sends a WhatsApp message to someone who did not expect it is a feature that can do real harm — to the shopper's trust, and to Myntra's ability to message anyone ever again. Almost all of that harm lives in the cases below, not in the happy path. Writing them down is most of the design work.

The rows are grouped by where they go wrong, not by severity.

---

## 1. Entry points and the save

| # | Situation | What should happen | Built? |
|---|---|---|---|
| 1.1 | Save from the **listing grid**, where there is no size selector at all | Save succeeds immediately. The size prompt appears when the shopper next opens the item or the wishlist — never as a blocking modal over the grid, which would break browsing |  yes |
| 1.2 | Save from the **PDP with a size already selected** | The selected size becomes the contemplated size with no extra question asked. This is the only friction-free path and it should feel like it |  yes |
| 1.3 | Save from the **PDP with no size selected** — likely the common case, since the heart sits above the size selector | Size prompt, phrased neutrally (§2.1) |  yes |
| 1.4 | Shopper saves the same item twice, in two sizes | Two separate watches. They are different questions and the brief's trigger matches on exact size |  no — one watch at a time |
| 1.5 | Shopper unsaves and re-saves | Treated as one save for the 30-day purchase window. **Open question in the brief §10** — whether a re-save restarts the clock must be defined before analysis, not after |  no — needs the clock rule decided first |
| 1.6 | Item saved before the experiment existed | No Fit Watch offer. Only items saved after assignment are in scope |  no — no experiment assignment |

---

## 2. Size capture

This is the section the observed PDP layout forces into existence. The wishlist heart sits **above** the size selector, so a shopper can save with no size, and the brief requires every watch to carry one.

### 2.1 The prompt itself

The wording is fixed and non-negotiable:

> **Which size are you considering?**

**Why that exact sentence.** It asks what the shopper is *thinking about*, not what size they *are*. The second version is a question about a person's body, asked by a shopping app, and it is both intrusive and unnecessary — the trigger only needs to know which size's reviews to watch.

**Banned entirely:** inferring size from gender, browsing history, past orders, photographs, or any demographic attribute. Not "not shown by default" — not computed at all.

| # | Situation | What should happen | Built? |
|---|---|---|---|
| 2.2 | Shopper dismisses the size prompt | Item stays saved. No watch, no nagging. Offer again on the next visit to the item, once |  yes |
| 2.3 | Shopper picks a size that is currently out of stock | Allow it. They may be watching for restock as well as fit. But the alert is suppressed while the size is unavailable (§6.4) and the confirm screen says so plainly |  yes |
| 2.4 | The product has no size dimension at all — a bag, a fragrance | Not an eligible product. No Fit Watch offer anywhere on it |  no — no non-sized product in the data |
| 2.5 | Sizes are numeric or brand-specific rather than S/M/L | Show whatever the catalogue holds, verbatim. Never normalise across brands — a brand's 32 is not another brand's 32, and pretending otherwise is exactly the error the feature exists to fix |  no — S/M/L only |

---

## 3. Evidence availability

The module runs **before** Follow is offered, so the shopper sees the available evidence before deciding whether future updates would help.

| # | State | What the shopper sees | Built? |
|---|---|---|---|
| 3.1 | **Plenty of evidence** for the size — several verified size-M reviews with fit outcomes | Show the evidence and keep Follow visible. Explain that the current evidence may already be enough, while leaving the choice to the shopper |  yes |
| 3.2 | **Thin evidence** — one or two size-M reviews | Show them, labelled with the count, then offer Follow |  yes |
| 3.3 | **No evidence for this size**, though the product has reviews in other sizes | *"No fit reviews yet for size M."* Do **not** show size-L reviews as a substitute. Offer Follow |  yes |
| 3.4 | **Reviews disagree** — one says tight, one says loose | Show the disagreement, not an average. *"2 reviews for size M: 1 tighter than expected, 1 as expected."* Averaging two contradictory reports into a single reassurance is the most tempting and most dishonest thing this module could do |  yes |
| 3.5 | Evidence exists but has **no fit information** — rating-only, or "nice product" | Counts as no evidence. Show the empty state, offer Follow |  yes |
| 3.6 | A customer photograph exists | Show it, labelled *"Customer-submitted photograph"*. Never *"someone with your body type"* |  yes |
| 3.7 | Product is brand new — no reviews in any size | *"Not enough evidence yet."* Offer Follow. This is the case Follow is most useful for and least likely to pay off in 30 days |  yes |
| 3.8 | Shopper taps **Try another size** after seeing evidence | Remove the current wishlist save and return to *"Which size are you considering?"*. Choosing a size shows its evidence without silently saving the product again |  yes |

---

## 4. Consent

| # | Situation | What should happen | Built? |
|---|---|---|---|
| 4.1 | Auditable WhatsApp consent exists covering this message category | Lightweight confirm with the masked number and a `Change` option. Still a confirm — never a silent enrolment |  yes |
| 4.2 | No consent, or consent whose scope, source, timestamp or policy version cannot be produced | Treat as **not consented**. One-tap opt-in with the full purpose sentence |  yes |
| 4.3 | The user accepted general Terms and Conditions, and gave a delivery phone number | **Not consent.** The brief is explicit that T&Cs are not a bulletproof substitute. Collect the opt-in |  yes |
| 4.4 | Shopper declines the WhatsApp opt-in | Item stays saved. **No watch is created** in the MVP — WhatsApp is the only channel being tested, so a watch with no delivery path would be a promise the feature cannot keep. Say so: *"We'll keep this saved. We can't send fit updates without WhatsApp."* |  yes |
| 4.5 | Consent withdrawn while a watch is running | Watch keeps running; the wishlist keeps updating; **no external message ever sends**. The shopper loses the interruption, not the information |  yes |
| 4.6 | Shopper taps `Stop fit updates` in the WhatsApp message | Watch stops immediately. Record whether this is a stop for *this watch*, for *fit updates as a category*, or for *WhatsApp entirely* — collapsing the three loses the difference between "not this shirt" and "never contact me" |  partial — recorded as a per-watch stop |
| 4.7 | Phone number changes, or becomes invalid | Not consented. Suppress and re-collect |  no — shows an out-of-scope note |
| 4.8 | The shopper blocks or reports Myntra on WhatsApp | Hard stop on every watch. This is a channel-level trust event, not a per-item one |  yes |

---

## 5. What does and does not trigger

The prototype must let a reviewer attempt each of the non-triggers and watch nothing happen. A rule you cannot see fail is a rule nobody believes in.

### 5.1 Qualifies

All nine must be true: verified purchase of the exact product · purchased size matches the watched size exactly · the evidence was not in the snapshot taken at Follow · it passed moderation · it carries real fit information · it is not a duplicate or seeded · the product and size remain purchasable · the watch is active · the shopper is still reachable.

### 5.2 Does not qualify

| # | Injected evidence | Reason it fails | Built? |
|---|---|---|---|
| 5.3 | A verified size-**L** review | Size mismatch. The single most important non-trigger to demonstrate — it is what separates this from a generic new-review alert |  yes |
| 5.4 | A five-star rating with no text | No decision value |  yes |
| 5.5 | *"Nice product, fast delivery"* | No fit information |  yes |
| 5.6 | An older review that was re-indexed after Follow | Present in the snapshot. **New means new** |  yes |
| 5.7 | A review still awaiting moderation | Not approved |  yes |
| 5.8 | A near-duplicate of an existing review | Duplicate |  yes |
| 5.9 | A merchant lifestyle image dressed as customer evidence | Not a verified customer submission |  yes |
| 5.10 | A verified size-M review posted *before* Follow | In the snapshot. Should have been shown in the evidence module instead |  yes |

---

## 6. Suppression — it qualified, but nothing is sent

The distinction that carries the brief's *"one source of truth"* principle: **the wishlist always updates; the message is what gets suppressed.** In every row below, the shopper finds the new evidence waiting when they next open their wishlist.

| # | Condition at send time | Built? |
|---|---|---|
| 6.1 | The item was already purchased |  yes |
| 6.2 | The item was removed from the wishlist |  yes |
| 6.3 | The watch expired or was stopped |  yes |
| 6.4 | The watched size is out of stock |  yes |
| 6.5 | Consent was withdrawn, or the number went invalid |  yes |
| 6.6 | The WhatsApp account blocked or reported Myntra |  yes |
| 6.7 | The evidence was removed or downgraded after it qualified |  yes |
| 6.8 | It is inside quiet hours, or the shopper's global contact-pressure cap is spent |  yes |

### 6.9 The one-message cap

One external alert per watch, for its whole 30-day life. A second qualifying review updates the wishlist and sends nothing.

**The trade-off, stated plainly:** if we cap at one, we protect the WhatsApp channel and keep the experiment readable, but we lose the shopper who would have been convinced by the *third* review rather than the first. If we did not cap, we would gain that shopper and risk the channel. The cap wins for a first test because a damaged WhatsApp sender reputation is not something a later experiment can undo.

### 6.10 Several watches qualify at once

Queue or aggregate. Never send three WhatsApp messages in a minute. In the MVP, the simplest honest behaviour is to send for the earliest-created watch and let the others update the wishlist silently.

### 6.11 Unread alert

Do **not** escalate to push, email or SMS. An ignored fit update is an answer.

---

## 7. The message and where it lands

| # | Situation | What should happen | Built? |
|---|---|---|---|
| 7.1 | The qualifying review is **text only, no photo** | *"added new fit feedback"*. Never imply a photo exists |  yes |
| 7.2 | The qualifying review **has a photo** | *"added a new photo and fit review"*. The photo itself stays **off** WhatsApp in the MVP — the message carries the product thumbnail only. Customer content is shown on Myntra after the tap, subject to review-use consent |  yes |
| 7.3 | Shopper taps the link | Lands on the exact product, size M preselected, the new review highlighted with its date and purchased size. **Not** the top of the product page — the brief is explicit, and landing at the top wastes the one interruption the feature gets |  yes |
| 7.4 | The item sold out between send and tap | Land anyway, show the evidence, say the size is unavailable. Do not redirect to a similar product — the shopper came for a specific answer |  yes |
| 7.5 | The deep link fails | Log it. The rate of this is a guardrail metric, because a broken destination spends the shopper's trust and returns nothing |  no — the link cannot fail here |
| 7.6 | The shopper is logged out when they tap | Show the product and the evidence. Ask for login only at Buy |  no — there is no login |
| 7.7 | Shopper arrives and the new review contradicts the older ones | Show all of them. Never hide the disagreement to make the alert look justified |  yes |

---

## 8. Language and harm

Six phrases that must appear nowhere — checked by text search across every file in Phase 7.

| Banned | Why |
|---|---|
| *"Someone with your body type"* | Size is not body similarity. A verified size-M buyer may be a different shape entirely |
| *"This will fit you"* / *"Perfect fit guaranteed"* | A promise the feature cannot keep, and a returns liability |
| *"Most people like you bought M"* | Requires validated comparable attributes the MVP does not have |
| Any coupon, cashback or discount | Barred from the solution space, and it would make the experiment unreadable — a purchase lift could be the money, not the evidence |
| *"Only 3 left"*, countdowns, urgency | The feature's whole claim is that it removes doubt rather than manufacturing pressure |
| *"Fewer returns"* / any returns promise | One published study of 496,365 items found size-finder users returned **more** (`docs/open-decisions.md` F2). The claim is unsupported and the opposite is plausible |

Also barred: any inferred or displayed body attribute, and any language that treats a fit outcome as a verdict on the shopper rather than on the garment.

---

## 9. Demo integrity

Cases that exist only because this is a prototype, and that a reviewer will probe.

| # | Situation | What should happen | Built? |
|---|---|---|---|
| 9.1 | A reviewer thinks the WhatsApp message is real | The card is visibly labelled as a simulation. Nothing that looks like a send confirmation |  yes |
| 9.2 | A reviewer asks whether the numbers are real | Every review, rating and count is labelled invented, on screen and in `context.md` §4 |  yes |
| 9.3 | The reviewer panel is mistaken for a Myntra feature | It is styled as a developer tool, sits outside the phone frame, and is explicitly labelled *Reviewer tools* |  yes |
| 9.4 | A reviewer reaches a dead end after injecting an odd combination | A reset control returns to Day 0 with a clean state |  yes |
| 9.5 | Someone reloads the page mid-flow | State is held in memory and resets to Day 0. Documented rather than fixed — persistence is not worth the complexity here |  documented, not fixed |

---

## 10. Deliberately not covered

Written down so the gaps are choices rather than oversights.

| Not covered | Why |
|---|---|
| Multiple users, or experiment assignment | One shopper. Randomisation is a property of the real test, not of a walkthrough |
| Real verified-purchase or moderation systems | Mocked as flags. Building them would prove nothing about the product decision |
| Actual WhatsApp delivery, templates, or Meta approval | Requires a business account, a template review and legal sign-off. All are pre-launch checklist items, not prototype items |
| Return and cancellation guardrails | They mature after the 30-day window and cannot be shown in a click-through |
| Accessibility audit | Should be done before any real build. Out of scope for the prototype, and saying so is better than implying it was checked |
| Landscape and tablet layouts | Both source screenshots are portrait mobile, and the WhatsApp story is a phone story |
