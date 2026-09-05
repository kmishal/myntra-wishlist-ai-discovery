# Architecture — WhatsApp Fit Watch prototype

Build doc. Internal working reference, not a panel artefact.

**Reads alongside:** `context.md` (why this exists, what it is not) · `edgecases.md` (the states this design has to survive).

**Not to be confused with** `docs/architecture.md`, which is the AI discovery engine's build doc and has nothing to do with this.

---

## 1. What this doc decides — and what it doesn't

**Decides:** the screens, what each one shows, the shape of the invented data, how a watch moves between states, how time is simulated, which parts are honest mock-ups of real systems and which are pure theatre, and how the thing gets on the public internet.

**Doesn't decide:**

| Question | Lives in |
|---|---|
| Why we are building this at all | `context.md` |
| What order to build it in | `implementation-plan.md` |
| What happens when the happy path breaks | `edgecases.md` |
| Whether the feature should ship for real | The source brief §12, and ROADMAP Stage 8 |

Nothing below is settled by taste. Each choice either follows from the brief, from an observed Myntra screenshot, or is a trade-off with the cost written next to it.

---

## 2. The core constraint that shapes everything

This is a **prototype**, so the hard parts of the real system — verified-purchase linkage, review moderation, consent auditing, a message queue — are not built. What is left is the part that actually has to be right for a reviewer: **the sequence of screens a shopper sees, and the honesty of the words on them.**

So the architecture optimises for one thing: **every screen state in `edgecases.md` must be reachable by clicking, not by editing code.** A demo that can only show the happy path proves nothing that a slide could not.

---

## 3. Screen inventory

Eleven screens. Two are copied from observed screenshots, one is reconstructed, eight are new.

### 3.1 Observed — product listing grid

*Source: Myntra mobile app screenshot, 5 Sep 2026.*

What is on it, so the prototype can match it:

- **Top bar:** back arrow · Myntra "M" wordmark · magnifier · outline heart (wishlist) · bag.
- **Two-column card grid.** Each card: product photo, brand in bold uppercase, product name in grey below it, struck-through MRP, current price, percent-off in orange, and a green *"Best Price ₹X with offer"* line.
- **Rating chip** bottom-left over the photo: `4.4 ★ | 7.4k`, dark translucent pill.
- **Outline heart** on the right of the brand/name row — this is the save control on this surface.
- **Badges:** a yellow `fwd` brand tag, a grey `AD` tag, a purple `BESTSELLER` ribbon.
- **Floating bottom bar:** Sort · Men · Brand · Occasion · Filters, in a white pill.

**Why it is in the prototype at all:** it is one of the two places a save happens, and a save from here carries **no size** — which is what makes `edgecases.md` §2 necessary. Without this screen the size-capture gap is invisible.

### 3.2 Observed — product detail page (PDP)

*Source: Myntra mobile app screenshot, 5 Sep 2026. Product: Rigo Polo Collar Cotton T-shirt, ₹454, MRP ₹1,299, 65% off, 3.6 ★ from 932 ratings.*

- **Top bar:** back arrow · rounded "Search in Myntra" field with the M logo · heart · bag.
- **Full-bleed product photo** with a purple `30Day BestPrice` ribbon top-left, a rating chip `3.6 ★ | 932` bottom-right, and a circular creator-video bubble bottom-right.
- **Three action buttons in a row directly under the photo:** 360° view · **heart (wishlist)** · share.
- **Title block:** brand bold, product name regular, `MRP ₹1,299` struck through, `₹454` large, `65% OFF!` in a coral badge, then an orange `30Day BestPrice` line.
- **Two primary buttons:** `Buy Now` (outlined pink) and `Add to Bag` (solid pink).
- **The size selector is below the fold** — not visible in the screenshot.

**The finding that matters:** the heart sits *above* the size selector. **A shopper can save this item without ever having chosen a size.** The brief requires every watch to carry an explicit size, so the prototype must ask for one after the fact. This is not an edge case in the small sense — on this layout it is likely the common case.

### 3.3 Reconstructed — wishlist Collections

*Not observed. Built from description. Flagged in `context.md` §7.2.*

Myntra's wishlist is organised into named collections. The prototype shows a single default collection as a two-column grid of saved items, each card carrying the product photo, brand, name, price and — new — the **Fit Watch state badge** (§5.3).

**Cost of the reconstruction being wrong:** cosmetic only. Nothing in the feature logic depends on how collections are arranged. If the real layout differs, the badge simply moves.

### 3.4 New — the eight Fit Watch screens

| # | Screen | Job |
|---|---|---|
| 1 | **Size prompt** | *"Which size are you considering?"* — neutral, no inference, appears when a save carried no size |
| 2 | **Evidence module** | The strongest existing verified evidence for the chosen size, shown **before** anything is offered |
| 3 | **Follow offer** | `Follow fit updates` / `Not now`. Only appears when the evidence is thin |
| 4 | **Consent** | Two variants — lightweight reuse of existing consent, or a fresh one-tap opt-in |
| 5 | **Watch confirmed** | *"We'll watch size M for 30 days and alert you once if meaningful new fit evidence appears"* |
| 6 | **Time control** | The demo's clock. Advance days, inject an event, trigger a suppression |
| 7 | **WhatsApp alert** | A WhatsApp-styled message card. Deliberately unmistakable as a simulation |
| 8 | **Evidence destination** | Where the alert's link lands — the exact new review, size preselected, contradicting reviews still visible |

---

## 4. The flow

```mermaid
flowchart TD
    A[Listing grid or PDP] -->|tap heart| B{Size selected?}
    B -->|yes| D[Evidence module]
    B -->|no| C[Size prompt] --> D
    D --> E{Evidence sufficient?}
    E -->|yes| F[Shopper decides now<br/>no watch created]
    E -->|no| G[Follow offer]
    G -->|Not now| H[Saved, no watch]
    G -->|Follow| I{Auditable WhatsApp consent?}
    I -->|yes| J[Lightweight confirm]
    I -->|no| K[One-tap opt-in]
    J --> L[Watch active · 30 days]
    K --> L
    L --> M[Time advances]
    M --> N{New evidence qualifies?}
    N -->|no, 30 days pass| O[Watch expired]
    N -->|yes| P{Any suppression condition?}
    P -->|yes| Q[Wishlist updated<br/>no message sent]
    P -->|no| R[One WhatsApp alert]
    R --> S[Evidence destination]
    S --> T[Buy · keep saved · stop updates]
```

**The two branches most demos would skip, and this one must not:** `E → F` (the evidence was already good enough, so nothing is offered — the feature declining to sell itself) and `P → Q` (the evidence qualified but the message was suppressed, and the wishlist still updated). Both are in `edgecases.md`.

---

## 5. Data

All invented. One product, one shopper, six reviews, one watch.

### 5.1 The five objects

Field names follow the brief's minimum data model, trimmed to what a prototype can honestly carry.

| Object | Fields |
|---|---|
| **Product** | `product_id`, `brand`, `name`, `mrp`, `price`, `rating`, `rating_count`, `image`, `sizes[]`, `size_availability{}` |
| **Watch** | `watch_id`, `product_id`, `size`, `save_ts`, `follow_ts`, `expiry_ts`, `state`, `evidence_snapshot[]` |
| **Evidence** | `evidence_id`, `purchased_size`, `verified_purchase`, `fit_outcome`, `text`, `has_photo`, `moderation_state`, `created_day` |
| **Consent** | `channel`, `purpose_scope`, `destination_masked`, `status`, `consent_ts`, `source`, `copy_version` |
| **Notification** | `notification_id`, `watch_id`, `evidence_id`, `queued_day`, `sent_day`, `suppression_reason` |

### 5.2 The evidence snapshot — the one piece of real logic

`evidence_snapshot[]` is the list of evidence IDs that existed **at the moment Follow was tapped**. New means *not in that list*. Everything else about the trigger is a rule the prototype checks in the browser; this one field is what stops the demo relabelling old reviews as an update, which is the single most dishonest thing a feature like this could do.

It is three lines of code and it is the reason the feature is defensible. It gets built in Phase 3, not left to last.

### 5.3 Watch states

```mermaid
stateDiagram-v2
    [*] --> none: item saved
    none --> active: Follow + consent
    active --> triggered: qualifying evidence
    triggered --> active: alert sent (one only)
    active --> expired: 30 days
    active --> stopped: shopper taps Stop
    active --> ended_purchased: item bought
    active --> ended_removed: unsaved
    expired --> [*]
    stopped --> [*]
    ended_purchased --> [*]
    ended_removed --> [*]
```

`triggered → active` rather than `triggered → done` because the watch keeps running for the rest of its 30 days — it just cannot send a second message. The wishlist keeps collecting qualified evidence silently. That is the brief's *"one source of truth"* principle: miss the WhatsApp, lose nothing.

### 5.4 The badge shown on the wishlist card

| State | Badge |
|---|---|
| `none` | none |
| `active` | *Watching size M · 24 days left* |
| `triggered` | *New fit review for size M* — with a dot |
| `expired` | *Watch ended* |
| `stopped` | none |

---

## 6. The simulated clock

There is no real 30-day wait, so time is a number the demo controls.

**Design:** a persistent strip at the bottom of the prototype — visually separate from the app, styled as a developer tool, never mistaken for Myntra UI. It carries:

- **Day counter** — `Day 0 of 30`.
- **Advance** — +1 day, +7 days.
- **Inject event** — post a new verified size-M review · post a size-L review (should not trigger) · post a rating-only review (should not trigger).
- **Force a condition** — mark item purchased · remove from wishlist · withdraw consent · mark size M sold out.

**Why a visible control rather than a scripted animation:** a scripted demo shows the story you chose. A control lets a reviewer try to break it — inject the size-L review and watch nothing happen. The non-triggers are the proof that the rules exist, and you cannot show a non-trigger without letting someone attempt it.

**Cost:** it is more work than a linear click-through, and a reviewer can reach a dull state. Accepted.

---

## 7. Real, mocked, or theatre

The line this table draws is the one a reviewer will test.

| Piece | Status | What that means |
|---|---|---|
| Screen flow and all copy | **Real** | Exactly what would ship |
| Evidence snapshot / new-means-new | **Real logic** | Genuinely computed, not staged |
| Size-match rule for triggering | **Real logic** | A size-L review genuinely fails |
| Qualification rules (rating-only, duplicate, unmoderated) | **Real logic** | Checked in the browser |
| Suppression checks before send | **Real logic** | All eight conditions checked |
| Watch state machine and 30-day expiry | **Real logic** | Against the simulated clock |
| Verified-purchase status | **Mocked** | A flag on the data; no order system |
| Content moderation | **Mocked** | A field set by hand |
| WhatsApp delivery | **Theatre** | A styled card. No message leaves the browser |
| Consent record | **Mocked** | Correct shape, stored in the browser only |
| Experiment assignment | **Absent** | Nothing randomised; there is one user |
| Analytics events | **Mocked** | Written to a visible event log panel so the instrumentation plan is demonstrable |

**The event log panel** is worth its cost: the brief's §10 lists fifteen events, and a hiring panel is more likely to be impressed by seeing `fit_evidence_qualified` and `fit_alert_suppressed` fire with the right properties than by a prettier screen.

---

## 8. Technology, and the trade-off

**Choice: plain HTML, CSS and JavaScript in a handful of files. No framework, no build step, no dependencies.**

| If we do this | We get | We lose |
|---|---|---|
| Plain HTML/CSS/JS | Opens by double-clicking a file · deploys by copying it · still works in a year · matches `prototype/wireframes/engine-page-mockup.html` · nothing to install before the deadline | State management is manual, and if the prototype grows past ~1,500 lines it gets unpleasant to change |
| React or similar | Cleaner state handling as screens multiply | A build step, a dependency tree, and a class of failure — "it works locally but the deployed version is blank" — that costs a day nobody has |

Given eleven screens and one user, the plain version wins on every axis that matters under deadline.

**Files:**

```
prototype/fit-watch/
├── context.md
├── architecture.md
├── implementation-plan.md
├── edgecases.md
└── app/
    ├── index.html      screens as hidden sections, one shown at a time
    ├── styles.css      Myntra-matched tokens, WhatsApp card, demo strip
    ├── data.js         the invented product, reviews, consent, shopper
    ├── engine.js       watch state machine, qualification, suppression, clock
    └── app.js          screen routing, rendering, event log
```

**Visual tokens taken from the screenshots**, so nothing is guessed: Myntra action pink `#FF3F6C` (Add to Bag, discount badge), discount orange `#FF905A`, offer green `#03A685`, `30Day BestPrice` purple `#5B2E92`, body grey `#535766`, page white `#FFFFFF`. WhatsApp card colours are matched separately and used **only** inside the simulated message, never in the Myntra screens.

---

## 9. Deployment

ROADMAP 7.3 requires a public URL that works logged out.

**Choice: GitHub Pages**, serving `prototype/fit-watch/app/`. No account to create, no build to configure, and the repo already exists.

**The check is human and cannot be done from a terminal:** open the URL in a private browser window with no account and walk the whole flow. A private link fails the deliverable however good the build is.

---

## 10. Open

| # | Question | Blocks |
|---|---|---|
| 1 | The real Collections layout is unseen (`context.md` §7.2) | Nothing — cosmetic |
| 2 | Does the demo strip stay visible in the deployed version, or hide behind a keypress? | Phase 6. Leaning visible — a reviewer who cannot find the controls sees a broken prototype |
| 3 | Desktop-width behaviour: centre a phone frame, or let it stretch? | Phase 1. Leaning phone frame — both screenshots are mobile and the WhatsApp story is mobile |
