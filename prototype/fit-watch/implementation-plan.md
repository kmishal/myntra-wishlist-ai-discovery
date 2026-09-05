# Implementation plan — WhatsApp Fit Watch prototype

Build order. Turns `architecture.md` (what we are building and why) into a sequence of phases with an entry condition, an output and a go/no-go check.

**Nothing here re-decides anything.** If this plan and `architecture.md` disagree, the architecture doc wins and this file is out of date.

**Not to be confused with** `docs/implementation.md`, which is the AI discovery engine's build order.

---

## Status — 5 September 2026

**Phases 0–8 are complete and their gates pass.** The prototype lives in `app/` (five files, no build step), bundles to a single standalone page with `python3 prototype/fit-watch/build.py` → `dist/index.html`, and is deployed at <https://myntra-wishlist-q4em.vercel.app/>.

| Gate | Result |
|---|---|
| Phase 1 — trigger rules | **47 of 47 assertions pass.** Every non-trigger fails with the correct named reason; the size-L review, the rating-only review, the unmoderated review, the merchant image, the re-indexed review and the duplicate are each blocked |
| Phase 5 — one-message cap | A second qualifying review updates the wishlist and sends nothing |
| Phase 5 — suppression | All eight conditions checked at send time; in each case the wishlist still updates |
| Phase 7 — banned phrases | Clean. The sweep runs inside `build.py`, so it cannot be skipped |
| Phase 7 — edge-case coverage | `edgecases.md` **Built?** column filled: every row is reachable, or marked out of scope with a reason |

**Phase 8 passed on 5 September 2026.** Kaustubh completed the full journey in a private browser with no account.

**One addition beyond the brief:** a `fit_evidence_rejected` event, not in the brief's list of fifteen. The brief asks for a size-linkage accuracy metric, and a rejection rate cannot be computed without recording rejections.

---

## How to read this

Every phase has the same five parts.

| Part | Means |
|---|---|
| **Goal** | The one thing this phase exists to produce |
| **Entry** | What must already be true. Don't start without it |
| **Steps** | The work, in order |
| **Output** | Files on disk when the phase is done |
| **Gate** | A check that either passes or does not. If it does not, the phase is not finished |

A gate is not a code review. It is one thing you can do with your hands and see the result of.

---

## The build order, and why it is this order

The instinct is to build the screens first because they are visible. That is the wrong order here. **The riskiest part of this prototype is not the screens — it is the trigger logic**, because the whole feature's credibility rests on it genuinely refusing to fire when it should not (`architecture.md` §7). So the engine gets built early, tested against a bare page, and only then dressed.

The second reason: if time runs short, an ugly prototype with honest logic is a better artefact than a beautiful one that fakes the interesting part.

---

## Phase 0 — Shell

**Goal:** an empty prototype that can move between screens.

**Entry:** `architecture.md` §3 screen inventory agreed.

**Steps:**

1. Create `app/index.html` with eleven empty `<section>` blocks, one per screen, all hidden but one.
2. Create `app/app.js` with a single `show(screenId)` function that hides all and reveals one.
3. Create `app/styles.css` with the six Myntra colour tokens from `architecture.md` §8, and the phone frame — a fixed-width column centred on desktop, full-bleed on a phone.
4. Add a temporary navigation list of all eleven screen names so any screen is one click away during development.

**Output:** `app/index.html`, `app/app.js`, `app/styles.css`.

**Gate:** open `index.html` by double-clicking it and reach every one of the eleven screens by clicking. No server, no build.

---

## Phase 1 — The engine, with no UI

**Goal:** the trigger rules, working and provably correct, before a single Myntra pixel exists.

**Entry:** Phase 0 gate passed.

**Steps:**

1. Write `app/data.js` — the invented product (Rigo Polo Collar Cotton T-shirt, ₹454, from the observed PDP), its size list and availability, six reviews across sizes and quality levels, and one consent record. Every object matches the field list in `architecture.md` §5.1.
2. Write `app/engine.js`:
   - `createWatch(productId, size)` — stamps `follow_ts` and captures `evidence_snapshot[]`.
   - `qualifies(evidence, watch)` — the nine trigger conditions from the brief. Returns a **reason**, not just true/false, so a failing case can be displayed.
   - `suppressionReason(watch)` — the eight suppression conditions. Returns the first one hit, or null.
   - `advanceDays(n)` — moves the clock, expires watches, releases any evidence scheduled for those days.
3. Add a scratch page listing every review with the verdict `qualifies()` gives it and the reason.

**Output:** `app/data.js`, `app/engine.js`.

**Gate:** on the scratch page, the size-L review, the rating-only review and the unmoderated review each show as **not qualifying, with the correct reason**, and the good size-M review qualifies. Advancing 30 days expires the watch.

*This is the phase that matters. Do not move on if the reasons are wrong.*

---

## Phase 2 — The two observed Myntra screens

**Goal:** the listing grid and PDP, close enough to the screenshots that a Myntra user recognises them.

**Entry:** Phase 1 gate passed.

**Steps:**

1. Build the PDP: top bar, full-bleed image, `30Day BestPrice` ribbon, rating chip, the three-button row (360° · heart · share), title block with struck MRP and coral discount badge, `Buy Now` / `Add to Bag`.
2. Add the **size selector below the fold** — the real one is below the heart, and that placement is the point (`architecture.md` §3.2).
3. Build the listing grid: two-column cards, brand caps, price row, rating chip, heart on the name row, floating filter bar.
4. Wire both hearts to a `save(productId, size?)` call — the PDP heart passes a size only if one has been selected; the grid heart never passes one.

**Output:** two screens in `index.html`, styles in `styles.css`.

**Gate:** put the screenshot and the prototype side by side on a phone-width window. Colours, type weights and the button row read as the same screen. Saving from the grid produces a save with **no size**.

---

## Phase 3 — Save, size capture, evidence module

**Goal:** the part the shopper meets before anything is offered to them.

**Entry:** Phase 2 gate passed.

**Steps:**

1. Size prompt screen — *"Which size are you considering?"*, the size list, no preselection, no inference from anything. Appears only when the save carried no size.
2. Evidence module: filter evidence to the chosen size, show the verified-purchase marker, the fit outcome, the count, and **disagreement where reviews conflict**.
3. Build the three states the module must have: **enough evidence** · **thin evidence** · **none at all** (`edgecases.md` §3).
4. Build the Collections screen — saved-item grid with the Fit Watch badge slot, empty for now.

**Output:** three screens; `renderEvidence()` in `app.js`.

**Gate:** save without a size → get asked for a size → see size-specific evidence. Verify that the Follow offer remains visible in the **enough evidence**, **thin evidence** and **no evidence** states.

---

## Phase 4 — Follow and consent

**Goal:** the subscription, created only on a deliberate action, with the consent path visible.

**Entry:** Phase 3 gate passed.

**Steps:**

1. Follow offer — `Follow fit updates` and `Not now`, shown only in the thin-evidence and no-evidence states.
2. Consent screen, both variants: reuse of an auditable existing consent (masked number, purpose, `Change`), and a fresh one-tap opt-in with the full purpose sentence.
3. On confirm: write the consent record with copy version and timestamp, create the watch, capture the snapshot.
4. Watch-confirmed screen, and the `active` badge on the Collections card with a live day countdown.

**Output:** three screens; `follow()` and `recordConsent()`.

**Gate:** flip the shopper's stored consent from valid to absent in `data.js` and the flow moves from the lightweight confirm to the one-tap opt-in with no other change. `Not now` leaves the item saved with no watch and no consent record.

---

## Phase 5 — Clock, trigger, alert, destination

**Goal:** the story completes.

**Entry:** Phase 4 gate passed.

**Steps:**

1. Reviewer panel: keep only matching review, wrong-size review, purchased-before-review, consent-withdrawn and reset (`architecture.md` §6). Place it left of the phone and style it as a developer tool — it must never read as Myntra UI.
2. On each advance, run every active watch through `qualifies()` then `suppressionReason()`.
3. Qualifying and unsuppressed → update the wishlist badge **and** show the WhatsApp alert card.
4. Qualifying and suppressed → update the wishlist badge, show **no** alert, and name the suppression reason in the event log.
5. WhatsApp card: product thumbnail only — **no customer photo in the message**, per the brief — the correct wording for a text-only versus photo review, `See the new review` and `Stop fit updates`.
6. Evidence destination: exact product, size preselected, the new review highlighted and dated, contradicting reviews still on screen, and `Buy` / `Keep saved` / `Stop updates` all live.

**Output:** three screens; the reviewer test panel; `runTriggers()`.

**Gate:** inject a size-M review → one alert. Inject a second → **no second alert**, badge updates silently. Restart, mark the item purchased, then inject a size-M review → no alert, and the log says `suppressed: purchased`.

---

## Phase 6 — Instrumentation feedback

**Goal:** keep the instrumentation real without crowding the reviewer-facing interface.

**Entry:** Phase 5 gate passed.

**Steps:**

1. Record events internally through `logEvent()`.
2. Emit the events from the brief §10 that a prototype can honestly emit: `wishlist_item_saved`, `fit_evidence_impression`, `fit_watch_cta_viewed`, `fit_watch_started`, `whatsapp_consent_decision`, `fit_evidence_qualified`, `fit_alert_suppressed`, `fit_alert_sent`, `fit_alert_clicked`, `fit_evidence_opened`, `saved_item_add_to_bag`, `saved_item_purchased`, `fit_watch_stopped`.
3. Surface only the outcome needed to understand each retained test in the reviewer panel.

**Output:** compact reviewer feedback; `logEvent()`.

**Gate:** the retained reviewer tests show a plain-language outcome while their underlying events still fire.

---

## Phase 7 — Edge-case sweep

**Goal:** every state in `edgecases.md` reachable by clicking.

**Entry:** Phase 6 gate passed.

**Steps:**

1. Work `edgecases.md` top to bottom. For each row, reach the state in the browser.
2. Any state that cannot be reached: add the control that reaches it, or record in `edgecases.md` that the prototype does not cover it and why.
3. Check the banned language sweep — no *"body like yours"*, no *"this will fit you"*, no *"perfect fit"*, no coupon, no countdown, no *"only X left"*, no returns promise, anywhere in the copy.

**Output:** an updated `edgecases.md` with a coverage column filled in.

**Gate:** every row is either reachable or explicitly marked out of scope with a reason. Zero banned phrases, verified with a text search across `index.html` and the JavaScript files.

---

## Phase 8 — Deploy

**Goal:** a public URL that works with no account.

**Entry:** Phase 7 gate passed.

**Steps:**

1. Deploy the static app to Vercel.
2. Open the deployed URL on a phone and walk the whole flow.
3. Record the URL in `README.md` and tick ROADMAP 7.2 and 7.3.

**Output:** <https://myntra-wishlist-q4em.vercel.app/>.

**Gate: passed 5 September 2026.** Kaustubh opened the URL in a private browser, signed out, and completed the flow end to end.

---

## If time runs out

Cut in this order, from the first thing to go:

| Cut | Why it goes first |
|---|---|
| 1. Full Event Log interface (Phase 6) — cut | Impressive, but the brief's §10 instrumentation plan already exists in writing |
| 2. Listing-grid screen (Phase 2) | The PDP alone can carry the save, and the size prompt can be reached by not selecting a size on the PDP |
| 3. The consent-reuse variant (Phase 4) | Showing only the one-tap opt-in is the more conservative of the two and still makes the point |
| 4. Collections screen (Phase 3) | It is the reconstructed one; a badge could sit on the PDP instead |

**Never cut:** the qualification reasons, the suppression checks, or the evidence snapshot. Those are the feature. Everything else is its packaging.
