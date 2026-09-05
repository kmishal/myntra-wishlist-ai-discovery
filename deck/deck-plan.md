# The deck — build spec

**A self-contained brief for building Deliverable 2 of this fellowship submission.**
Everything needed is in this file. Paths to the underlying work are listed in §12 for anyone who
also has the repo, but nothing here depends on them.

---

## 0. What you are picking up

**The deliverable:** a **PDF deck, maximum 10 slides**, covering the whole project — how the
business goal breaks down, how an AI discovery engine was built and what it found, what real
shoppers said, the problem chosen, the solution, the prototype, success measures and risks.
It also carries **Deliverable 1's required slide** explaining how the engine works.

**The files, all in `deck/`:**

| File | What it is |
|---|---|
| `deck.html` → `deck.pdf` | The submission deck |
| `deck-playful.html` → `deck-playful.pdf` | Same ten slides, same numbers, conversational voice — for a live walk-through |
| `palettes.css` | Four palettes and the contract any palette must clear (§3) |
| `check-deck.py` | Proves every mechanical rule. Run it after any change |
| `make-samples.py` | Renders one sample page per palette, for picking colours by eye |

**Status:** **all ten slides are written.** Slides 7–10 now carry the solution decision, the live
prototype journey, the success framework, and the solution-specific risks and rollout. Both HTML
decks pass `deck/check-deck.py`; the PDFs must be re-rendered and inspected after any change.

**The one standing instruction.** Every figure in this document has a source. **Do not invent
numbers, quotes, respondent details or research findings.** If you need a figure that is not in
§8, say so and stop — a made-up number in a deck like this is worse than a gap, because the whole
argument rests on the claim that every number traces back to a real person.

---

## 1. The assignment, and its seven strict rules

**Deliverable 2, verbatim from the brief:**

> **10-slide deck**, covering: 1. Business metric decomposition · 2. Discovery engine findings ·
> 3. Primary research · 4. Problem definition · 5. Solution rationale · 6. MVP · 7. Success
> metrics · 8. Risks and mitigation

**The deck guidelines, verbatim and marked "(strict)":**

> 1. The Fellow's name must NOT appear anywhere in the slide deck.
> 2. Maximum 10 slides.
> 3. Font size 14 — **strictly** adhered to.
> 4. Slide titles must state the KEY MESSAGE of the slide, not the section name.
>    Bad: "Problem". Good: a succinct statement of the problem itself.
> 5. If using a background colour, ensure text remains readable.
> 6. Choose colours with colour-blind readers in mind.
> 7. Link supporting artefacts (e.g. survey URLs) via hyperlink, and ensure the reader has access
>    to those documents.

**How each is satisfied:**

| Rule | How |
|---|---|
| 1 · No name | Nothing in either deck carries it. **The GitHub repo is never linked** either, because the name is in every commit — the published findings page and the prototype are linked instead. `check-deck.py` fails on both the name and a GitHub URL |
| 2 · ≤10 slides | Exactly 10. Checked mechanically |
| 3 · Font 14 | **Read as the body-text floor, not the only size.** No text anywhere is below 14pt; titles and big numbers sit above it. See the note below |
| 4 · Message titles | Every title is a sentence that states the finding. "The obvious guess is price. Price is 3.1%." — not "Findings" |
| 5 · Readable on colour | Every text-on-background pair is measured, not eyeballed. §3 |
| 6 · Colour-blind | Two rules: colour never carries meaning alone (every coloured element also has a word on it), and the two accent hues must stay measurably apart under simulated colour blindness. §3 |
| 7 · Working links | Two on the deck today, both needing a logged-out check by a human. §10 |

**On rule 3, stated plainly rather than buried.** A literal reading — every character at exactly
14pt, titles included — produces a deck with no hierarchy, where the key numbers don't stand out.
Four decks graded top of this cohort all read it as a floor and used large display numbers and
titles. This deck does the same: **14pt is the minimum, nothing goes under it, and the sizes above
are used only for slide titles and stat callouts.** A marker reading the rule literally could
object; the mitigation is that no *text* is under 14pt anywhere, which is the readable-and-fair
reading.

---

## 2. The page, and the type maths

The slide is **13.333in × 7.5in** — the standard 16:9 deck page. At 96dpi that is
**1280 × 720 px**, so **1pt = 1.3333px** on this canvas, and:

> **14pt = 18.67px.** That is why `--fs-body` is `18.67px`. It is not an approximation.

| Token | px | pt | Used for |
|---|---|---|---|
| `--fs-body` | **18.67** | **14** | All body text, table cells, captions, footnotes, nav. **The floor** |
| `--fs-title` | 26.67 | 20 | Slide titles (33.33 / 25pt in the playful deck) |
| `--fs-stat-sm` | 30.67 | 23 | Grouped stat numbers |
| `--fs-stat` | 42.67 | 32 | Single stat callouts (44px in the playful deck) |
| `--fs-huge` | 64 | 48 | Playful deck only, one number per slide |

**Rules:** nothing below `--fs-body`, in a stylesheet or an inline style. No relative units
(`em`, `rem`, `%`) for font size — they can't be verified by reading the file, and the checker
warns on them. `@page { size: 13.333in 7.5in; margin: 0 }` and each slide is
`width:1280px; height:720px; overflow:hidden`.

**Because `overflow:hidden` clips silently, content that doesn't fit disappears without an
error.** Always render to PDF and *look at every page* after editing. This has bitten this deck
repeatedly.

---

## 3. The palette contract

**The palette is not fixed.** What is fixed is the contract below. Any palette that clears it is
allowed, and `check-deck.py` proves it by reading the `:root` block out of each deck.

| Token | Used for | Must clear |
|---|---|---|
| `--ink` | all body text | **4.5** contrast against paper and every tint |
| `--muted` | secondary text, captions, footnotes | **4.5** against paper and every tint |
| `--accent` | accent **text** at body size — card headings, key figures, links | **4.5** against paper and every tint |
| `--brand` | big numbers, borders, fills, pills | **3.0**; and if white text sits on it, white-on-brand also **3.0** |
| `--alt` | the second heading colour | **3.0** |
| `--paper` `--tint-a` `--tint-b` `--quiet` | surfaces | `--ink` clears **4.5** on each |
| `--line` | hairlines, card borders | decorative, no bar |

**Plus:** `--accent` and `--alt` must stay **≥ 0.30 apart under simulated deuteranopia and
protanopia**. Colour never carries meaning alone in these decks, but this stops the design leaning
on a distinction some readers cannot see.

**Four measured palettes are in `palettes.css`.** To change the look, copy one block over the
colour half of `:root` in both decks and run the checker. `make-samples.py` renders a sample page
of each so they can be compared side by side.

| Palette | Character | Colour-blind separation |
|---|---|---|
| **1 · Editorial neutral** *(current default)* | Teal and bronze on warm white. Reads like a research document | **0.48 / 0.44** — best of the four. Teal against bronze sits on the blue–yellow axis, which red-green colour blindness leaves intact |
| **2 · Cool professional** | Slate and indigo, one bronze accent. The familiar enterprise look | 0.50 / 0.51 |
| **3 · Mono + one colour** | Black, white, greys, one red. Prints correctly in black and white | 0.44 / 0.34, with the widest lightness gap |
| **4 · Myntra brand** | Kept so the decision is reversible. **Not the default** | 0.36 / 0.40 — weakest, and the only palette whose `--brand` cannot carry body-size text |

**One correction worth knowing**, in case someone reaches for the obvious choice: in the cool
palette, indigo against **teal** scores only **0.17** under deuteranopia — worse than the Myntra
pair. Bronze takes it to 0.50. The obvious second accent was the wrong one.

---

## 4. How to write it

The audience is a hiring panel and a mentor, read as **an upper manager who is not in the
research**. The standard from executive-presentation guidance, and from the four graded cohort
decks: **lead with the decision, the risk and the business impact; put the method in a footnote.**

**So: every card leads with a plain sentence. The rigour moves to a smaller line underneath — it
is never deleted, because it is what makes the deck defensible if anyone digs.**

**Voice: `deck/deck.html` carries no first person.** No *we*, *our* or *us* anywhere on a slide.
The deck is read by people who were not in the room, and a first-person sentence reads as the
project talking about itself rather than about the shopper. Say what was done, not who did it —
"about 150 were read first, then the list was locked", never "we read about 150 first". The
method survives the swap; only the pronoun goes.

**Standing swaps. Use the right-hand column.**

| Don't write | Write |
|---|---|
| "statistically inseparable at n=191" | "too close to call — the gaps are smaller than the wobble you'd get from a different sample the same size" |
| "inter-model agreement" | "a second, different AI re-labelled a held-out sample, and the figure reported is how often the two agreed" |
| "the codebook was frozen" | "the list of reasons was written first, then locked before anything was counted" |
| "denominator", "base", "N of 19" | "out of the 19 people who answered" |
| a bare "U1 × U2 × … × U6" | keep the equation, but give every term a name and a plain question in the same cell — "U4 · Doubt settled — did they settle what they were still unsure about?" |
| "verbatim span" | "their exact words" |
| "a falsifiable claim" | "a claim that could be proved wrong" |
| "instrument" | name the actual thing — "the survey", "the engine" |
| "leverage on the user-level 30-day metric" | "how much of the goal it touches" |
| "actionability by a product change" | "can we actually build a fix" |
| "relevance filter, judged twice against two written rules" | "each one checked twice, against rules written down beforehand" |

**One term is kept and glossed once, because every number depends on it:** a **mention** — one
comment can raise two different problems, so the unit counted is problems raised, not comments.
Glossed on slide 2 in six words, then used freely.

---

## 5. The evidence rules — non-negotiable

There are **three tiers of evidence, and no slide and no sentence may mix two.** This is the
single rule that most protects the deck's credibility.

| Tier | What it is | Always reported as |
|---|---|---|
| **Our counts** | The discovery engine's output | a share of **mentions**, with the denominator: "28 of 191" |
| **Cited research** | Published studies | with **their** sample size: "a study of 496,365 items" |
| **The survey** | 20 people we asked directly | a **count against a named base**, never a percentage |

**The survey's four bases are different numbers and are not interchangeable:**

- **20 submissions** — non-blank rows
- **19 qualifying** — answered Yes to Q1; one answered No, which ends the form
- **17 savers** — of those, the ones who save without buying. **The only base with a free-text story**
- **2 control** — "if I save it, I buy it"; routed past the open box by design

Free-text answers are out of **17**. The tick-list questions are out of **19**.
**No percentage is ever computed on the survey** — with 19 people a percentage looks far more
certain than the evidence is.

**The five banned phrasings. These must not appear anywhere:**

1. ❌ *"X% of users"* — every engine figure is a share of mentions, never of people
2. ❌ Any accuracy claim — **no human labelled the validation set**, so it is inter-model agreement, never accuracy
3. ❌ Any severity, outcome or damage claim — severity was tried, judged unreliable and dropped
4. ❌ Any ranking **within the top four** fashion reasons — they are too close to separate
5. ❌ Any cited-research number blended into one of our counts

---

## 6. The ten slides

Titles below are the message-style titles the brief asks for. **All ten slides are written.**

### Slide 1 — the goal *(Part 2 · written)*
**Title:** *Myntra doesn't need more shoppers. It needs the ones who already saved something to
actually buy it.*

- **Three context cards.** The business is healthy (₹6,042.7 Cr revenue, up 18%, ₹548.3 Cr profit,
  up from a ₹782 Cr loss two years before — company filing, reported Sept 2025). The shoppers are
  already here (90 million monthly app users; India's fashion traffic almost doubled last year —
  Sensor Tower, early 2026, an estimate not a company figure). So the job is conversion.
- **The goal in one sentence:** of everyone who saves something, how many buy at least one saved
  item within 30 days? Two words decide everything — **people**, not items (forty saves and one
  purchase is a win), and **at least one** (getting over the line once is enough).
- **The decomposition, as a horizontal equation.** A boxed left-hand side — *% of savers who buy at
  least one saved item within 30 days* — then `=`, then one line saying the six terms are all rates
  over people, each measured only on whoever cleared the one before, and that they **multiply**.
- **Six factor cells, separated by `×`, not arrows.** The `×` is the point: this is a product, not a
  funnel of stages. Each cell carries its code, a short name, a plain question, and whether it can
  be measured today:
  **U1 · Intent** — did they mean to buy it, or just bookmark it? *Not measured* ·
  **U2 · Return** — did they come back to a saved item inside the 30 days? *Measurable* ·
  **U3 · Still buyable** — is one of those items still listed, in stock, in their size? *Measurable* ·
  **U4 · Doubt settled** — did they settle what they were still unsure about? **148 of 191 comments**, *not measured* ·
  **U5 · Bought here** — did they buy it on Myntra, or somewhere else? *Not measured* ·
  **U6 · Checkout** — did payment, address and delivery go through? *Measurable*.
- **One closing card, full width.** U4 is the term worth attacking: nearly four in five of the
  problems shoppers wrote about are about not being sure — not price, not checkout. Three of the six
  terms carry no number yet, so this is a map of where the goal breaks, not a measured funnel. The
  measurement gap rides on the cells themselves; it does not get a card of its own.

### Slide 2 — how the engine works *(Part 1 · written · this is also Deliverable 1's required slide)*
**Title:** *58,453 public comments from real shoppers say what stops them, so nothing here rests
on a guess.*

- **Five steps with the funnel on them.** 1 Gather — what shoppers wrote in public about buying
  clothes online, Reddit / App Store / Google Play → **58,453 comments**. 2 Sift — an AI kept only
  the ones about wanting something and not buying it, each checked twice against rules written
  beforehand → **333 kept**. 3 Pull out the reasons — one row per problem raised; a single comment
  can raise two, so the unit counted is problems, not comments → **435 problems · 237 people**.
  4 Sort into groups — about 150 read first, the list of 14 reasons written, **then locked** before
  anything was counted → **14 reasons**. 5 Count and challenge → **191 fashion · 4 rival explanations**.
- **Four short cards:** why locking the list matters (keep editing categories while you count and
  you can shape the answer into whatever story you wanted) · every number has a person behind it
  (all 435 stored with the shopper's exact words and a link) · nothing was overwritten (each step
  saved a new file) · **what this is not** — it's what shoppers *complain about*, not a survey of
  Myntra's customers; people who post are annoyed people, which is why slide 4 brings a second
  source.
- **Footnote, one line:** how the AI was checked — a second, different AI re-labelled a held-out
  sample, and the figure reported is how often the two agreed. **Never called accuracy**, because
  that needs a person marking the right answers and no person did.
- **Link:** the published findings page.

### Slide 3 — what it found *(Part 1 · written)*
**Title:** *The obvious guess is price. Price is 3.1% — and the four reasons that do dominate are
too close to separate.*

- **The tied four, shown as a group and deliberately not ranked:** returns feel unreliable **14.7%
  (28 comments)** · doubt about quality **14.7% (28)** · not sure about size and fit **14.1% (27)**
  · delivery has let them down **12.6% (24)**.
- **Why we won't rank them:** the gaps are smaller than the wobble from a different sample the
  same size. Calling one the winner would be reading noise. Breaking the tie is what slides 4–6 do.
- **Against that: price 3.1%, 6 comments out of 191.** And the brief rules out discounts as a
  solution anyway, so the answer was never going to be a price cut.
- **Three cards:** the one thing we can't say (not *"14.7% of Myntra's users"* — these are shares
  of problems people chose to post about, from 237 people) · the engine refused to pick (four rival
  explanations, each with the thing that would prove it wrong) · what we didn't do (no accuracy
  claim, no "this one hurts more", no ranking inside those four).
- **Footnote:** counted on the **191 fashion comments**, not the full 435 — the rest were beauty,
  outside this brief.

**Do not add a fashion-versus-beauty comparison to this slide.** The brief is fashion-only; the
footnote exists so nobody thinks the 191 denominator was cherry-picked, and that is all it is for.

**And do not claim price was our prediction.** No dated prior exists saying so. "The obvious
guess" is a claim about the obvious guess, not about us.

### Slide 4 — what shoppers said *(Part 3 · written)*
**Title:** *Open answers say money; forced choice says fit — and behaviour backs the forced
choice.*

- **A five-row verdict table** — what the comments said / what the 19 people said / verdict:

| The comments said | The 19 people said | Verdict |
|---|---|---|
| Fit and "how will it look on me" really do stop people | **12 of 19** ticked one of the two; **8 of 19** picked one as what mattered most | Confirmed |
| Price is a small reason — 3.1% | Money wins on an **open question** (9 of 17) but drops to **2 of 19** when people choose from a list | Refined |
| Waiting for the right occasion is almost never mentioned | **3 of 17** raised weather or an event without being asked | Missed |
| There is no single reason everyone shares | Correct — people ranked the reasons very differently from one another | Confirmed |
| Maybe it's trust in Myntra, not the product | A form can't answer that. Left open rather than guessed | Can't tell |

- **Why the list answer is the one to trust:** asked openly, people write *"too expensive"*;
  handed the same reasons as a list, they pick *"wasn't sure it would fit."* Price is the easy word.
  **Behaviour settles it** — nobody keeps a mental size chart for every brand, or orders two sizes
  planning to send one back, to save money. That is fit work, and it costs money.
  **The deck does not claim this gap was predicted in advance** — no dated prior exists, so the
  card argues from the behaviour instead.
- **Three cards:** a blocker with no name in the chain (**8 of 17** bought it somewhere else — 5 in
  a shop, 3 on another app) · read these as counts (the four bases, and that no percentage is
  computed) · said out loud: it is small (8 of 19 is not a majority; 19 volunteers).
- **Link:** *Every response, as submitted* — the survey responses sheet, on the counts card. It is
  the artefact the brief asks to be hyperlinked, and it must open for a reader who is not signed in.

### Slide 5 — the problem and who has it *(Part 4 · written)*
**Title:** *The page can't tell them how it will look on a body like theirs — so they save it and
go and find out somewhere else.*

- **The problem, as a pull quote:** they already **want** the item. What stops them is that the
  page can't tell them how it will fit, or how it will look on someone shaped like them. So they
  save it — **not as a wish, but to hold it open** — and go hunting for that answer themselves. The
  save waits until they find it, or dies while they're looking.
- **It's two questions, not one:** *will it fit me?* and *will it look right on me?* travel
  together, because people answer both the same way — by finding someone shaped like them.
  **A size chart only answers the first.**
- **Who they are:** people who save, then go and check. **A habit, not an age group.** All 19 do at
  least one checking behaviour before buying; **not one** decides from the page alone.
- **The three personas** — see §7. They double as the brief's required "existing user workarounds".

### Slide 6 — problem framing canvas *(Part 4 · written)*
**Title:** *Three problems were on the table — one is built, two are carried.*

**Six boxes, in this order and with this wording.** Three of the four graded cohort decks use
exactly this canvas, so it is worth matching:

1. **What is the true problem?** People save clothes they already want, because the page can't tell
   them whether it will fit or how it will look on them. So they find out elsewhere — or the save
   just sits there.
2. **Who is facing this problem?** Shoppers who save, then go and check before buying. A habit, not
   an age group. All 19 do at least one checking behaviour; not one buys straight off the page.
3. **How do we know it's real?** Three tiers, kept visually apart — the comments (32 of 191 are
   about exactly this) · the 19 people (8 picked it as what mattered most) · published research
   (fit doubt is a missing-information problem).
4. **Value for the shopper.** The checking stops being their job. They get the answer on the page,
   while they're deciding — instead of leaving to hunt for it, gambling on a return, or going to a
   shop.
5. **Value for the business.** Roughly **₹13–191 Cr** more sales a month, most likely near
   **₹53 Cr**. The range is wide on purpose — **the number that matters most has never been
   measured**, which makes it the first thing to start tracking.
6. **Why solve it now?** Traffic is growing faster than the site converts it, and the company is
   watching margins. Getting more from shoppers already here beats paying for new ones — and today
   **the checking happens on someone else's app.**

**Then a three-across strip:** Built — *will it fit and look right on me*, the only one of the
three a product change can settle in a single visit. Carried as a benefit — *is it worth the
money*, because a photo of the cloth being worn is evidence about the cloth. Carried as limits on
the design — *can I risk it here*: settle it in one visit, and don't touch returns (10 of 19 read
the policy **before** deciding, so it's working).

**Footnote:** chosen on **whether a product change can fix it**, not comment counts, since those
four are tied — and the rule was locked **before** we read the survey.

### Slide 7 — the solution *(Part 5 · written)*
**Title:** *Fit Watch ranks first, but its evidence layer has to prove the mechanism before
WhatsApp is tested.*

- **Three-option RICE table:** Fit Watch 7.2 · Fit-Evidence Drawer 3.9 · Kept-Purchase Size
  Memory 3.3. The lede says the scores are **product judgement — not measured Myntra results.** The
  internal `[assumed]` tag is *not* printed on a slide; the honesty is carried in words a reader
  outside the project can parse.
- **The three rows are labelled by what they are to each other,** because two of them are the same
  mechanism at different sizes and a reader will notice: Fit Watch is *the full proposition*, the
  Drawer is *layer 1 of Fit Watch, scored alone — no alert*, Size Memory is *a different mechanism*.
  The lede states it outright: the middle row is not a rival, it is the half that can ship in one
  session, and the table is asking whether to build the whole thing or only that half.
- **Decision:** Fit Watch is the full proposition; the Drawer is the first experiment and its
  same-session foundation; Size Memory is the fallback if new-review coverage is too sparse.
- **Sensitivity printed rather than hidden:** at the other assumptions shown, the alert must reach
  more than 32.5 per 100 eligible savers to beat the Drawer's 3.9. That rate is unmeasured.
- **Four rules remain visible:** no monetary incentive · immediate evidence first · returns
  unchanged · no promise that returns fall.

### Slide 8 — the prototype *(Part 5 · written)*
**Title:** *The prototype turns one saved item into one size-specific evidence watch, end to end.*

- **Four real screenshots:** choose size M · see today's size-specific evidence · receive one
  simulated WhatsApp alert · land on the exact new review with disagreement still visible.
- **Live link:** <https://myntra-wishlist-q4em.vercel.app/>. Kaustubh confirmed the complete journey
  in a private browser on 5 September 2026.
- **Boundary:** evidence snapshot, size match, qualification, eight send-time suppressions and the
  one-message cap are real logic; product data, verification flags, moderation and delivery are
  mocked. The engine's 47 assertions all pass.

### Slide 9 — success measures *(Part 6 · written)*
**Title:** *Only one number decides success; the rest explain it or catch harm.*

- **The one number:** percentage of assigned eligible users who buy at least one saved item within
  30 days. Every assigned user stays in the denominator, including non-followers and people who
  never receive an alert.
- **Early signs:** usable evidence coverage · qualifying new-evidence incidence · Follow acceptance.
- **Later proof:** treatment-control difference across later entry cohorts and inside the
  pre-defined *savers who verify* behaviour group.
- **Guardrails:** cancellations, multi-size ordering and fit returns · WhatsApp opt-outs, blocks and
  post-withdrawal sends · incorrect links and failed destinations.
- **Admission:** no target until the baseline and required test size are known. Three of the six
  steps on slide 1 cannot be measured today. Returns are a guardrail, never a claimed benefit.

### Slide 10 — risks and rollout *(Part 7 · written)*
**Title:** *Sparse evidence can kill Fit Watch before the interface does.*

- **Four watched risks:** sparse product-size review arrival · wrong evidence · WhatsApp fatigue ·
  purchase-quality harm. Each names its cost, signal and response.
- **Four rollout gates:** audit coverage · test the Evidence Drawer · test one reactivation alert in
  high-review-velocity categories · scale only proven product-size pairs. Each carries a stop rule.
- **Research limits stay on-slide in separate tiers:** primary research had 19 qualifying
  volunteers from a personal network, 17 with a saver story, and no interviews. In the engine,
  about half of 191 fashion mentions have no segment, two models agreed only 60% on the field, and
  the topic screen changed the source mix.

---

## 7. The three personas

Behaviour first, one first name so they are easy to talk about, and **nothing else invented.**
The survey collected **no age, city, job or income**, and the segment is deliberately a behaviour
rather than a demographic — so none of that appears. The slide says so outright: *first names are
ours; the behaviour, the count and the words are real.*

| Persona | Count | What they do | Quote used |
|---|---|---|---|
| **Priya · the photo hunter** | **14 of 19** — the most-ticked behaviour in the whole form | Scrolls past the brand's photos to find pictures from real buyers, looking for someone her size wearing it | R17 |
| **Aditya · the size-map keeper** | **8 of 19** track their size across brands | Carries a private size chart in his head — *large in this brand, medium in that one* — because the label can't be trusted | R13 |
| **Neha · the two-sizes orderer** | **5 of 19** buy both and send one back | Uses the return policy as a fitting room; orders more than she wants, keeps what fits, pays for it in hassle | R19 |

A fourth behaviour exists — trying the brand in a shop first — but it is **2 of 19**, too few to
build on. The slide says that rather than dropping it silently.

**The quotes, raw and as used.** They are trimmed and lightly punctuated for reading; the raw text
is given here so the edit is visible and reversible.

- **R17** — raw: *"Got to know about the clothing piece quality through reviews,  price
  fluctuations,  out of stock, found something else,  forget about the product all together."*
  On the slide: *"Got to know about the quality through reviews… found something else, forgot about
  the product altogether."*
- **R13** — raw: *"I also check my size because sometimes what happened i buy my actual size but
  still it comes loose to me"*
  On the slide: *"I also check my size, because sometimes I buy my actual size but it still comes
  loose on me."*
- **R19** — raw: *"I tend to like one pattern and buy them in all the colours available I have to
  hold myself back from buying all.. so I buy one in one colour first to see the fit and how it
  suits me"*
  On the slide: *"I buy one in one colour first, to see the fit and how it suits me."*

**A trap, if you go back to the raw data.** The respondent codes used in the findings write-up
(R02…R21) are the **CSV row index minus one** — CSV row 19 is R18. Check the offset before
attributing anything new.

**Avatars are inline SVG** — simple flat faces whose circle fill is `var(--brand)`, `var(--alt)`
and `var(--accent)`, so they follow the palette. **Never use a stock photograph of a real person**
next to a survey respondent's words.

---

## 8. Every number, with its base and source

Nothing here needs re-deriving. If a figure isn't in this table, it isn't established.

### The engine
| Figure | What it is | Source |
|---|---|---|
| 60,820 | Raw rows collected | `data/clean/` |
| **58,453** | The corpus, after removing **2,367** bot and moderator rows — not people, so not evidence | `data/clean/` |
| 5,854 | Survived the topic screen | Phase 2 gate |
| **333** | Judged relevant (the inclusive rule; the strict rule gave 251, both published) | `analysis/` |
| **435 problems from 237 distinct people** | Extracted mentions. **Every driver share sits on this, never on 58,453** | `analysis/mentions.csv` |
| **191** | Fashion mentions. **The headline denominator** | `analysis/ranked-table.csv` |
| **148 of 191 · 77.5%** | Land on step 4, settling doubt | metric decomposition |
| 0 | Mentions on step 6, checkout | metric decomposition |
| **28 · 14.7%** | Returns feel unreliable | ranked table |
| **28 · 14.7%** | Doubt about quality and durability | ranked table |
| **27 · 14.1%** | Size and fit uncertainty | ranked table |
| **24 · 12.6%** | Delivery / fulfilment track record | ranked table |
| **6 · 3.1%** | Price — fashion only (38 · 8.7% across all 435) | ranked table |
| **32 of 191 · 16.8%** | Everything the chosen problem covers (27 size-and-fit + 5 appearance-on-me) | computed from ranked table |
| 14 | Reasons in the locked list | `analysis/codebook.md` |
| ~50% | Fashion mentions carrying no segment; two models agreed on the segment field only **60%** of the time | segment analysis |

### The survey — bases: 20 submissions · 19 qualifying · 17 savers · 2 control
| Figure | What it is |
|---|---|
| **12 of 19** | Ticked "wasn't sure it would fit" or "wasn't sure how it would look on me" (Q10) |
| **11 of 19** | Ticked "I wasn't sure how it would look on me" — **the most-ticked single option in the form** |
| **8 of 19** | Picked one of those two as what mattered most (Q11) — 4 fit, 4 look-on-me |
| **2 of 19** | Picked a money reason as what mattered most |
| **9 of 17** | Gave a money reason in the open box (Q5) |
| **2 of 17** | Named fit or appearance in the open box |
| **3 of 17** | Raised weather or an occasion unprompted — against **1 mention in 191** from the engine |
| **8 of 17** | Bought it somewhere else — 5 in a shop, 3 on another app |
| **10 of 19** | Read the return policy **before** deciding to buy |
| **19 of 19** | Perform at least one evidence-assembly behaviour. **Not one decides on the listing alone** |
| **13 of 19** | Perform at least one fit-evidence behaviour |
| **14 · 10 · 9 · 8 · 5 · 5 · 5 · 2 of 19** | Q15 behaviours: real-buyer photos · read return policy first · checked price on another app · tracked size across brands · ordered two sizes · bought an alternative when sold out · asked a friend · tried in a shop then ordered |
| **13 of 19** | Have had an item "look nothing like the photos". **A lifetime experience, not a reason for a specific non-purchase — it must never be quoted as a blocker count** |

### Cited research and market context — *never blended with the counts above*
| Figure | Source |
|---|---|
| **496,365 items** — size-finder users returned **more**, not fewer | Published study. **This is why no returns reduction may ever be promised** |
| ₹6,042.7 Cr revenue FY25, up 18%; ₹548.3 Cr profit, up from a ₹782 Cr loss in FY23 | Company filing with the Registrar of Companies, reported Sept 2025 |
| 90 million monthly active app users, March 2026; more than 45% of India's online-fashion marketplace transactions | Sensor Tower, *State of eCommerce 2026*. **A panel estimate; the method is not disclosed, so quote it as approximate** |
| India's fashion traffic 1.4 billion monthly visits in Q1 2026, up 98.3% year on year | Same source |

### The sizing — illustrative, not a forecast
**₹13–191 Cr incremental monthly GMV, central case ≈ ₹53 Cr.**
Chain: 90M monthly users × 20–35% who save × **17–42%** blocked by fit or appearance × 3–8% the fix
moves × ₹1,400–1,800 average order.

**Two things must be said whenever it appears.** The 17–42% band **is the two instruments kept
apart** — the low end is our own count (32 of 191), the high end is the survey (8 of 19); they are
never averaged, because that would silently merge a count over 191 mentions with a count over 19
people. And the **fifteen-fold spread is the point**: the conversion-lift input is a pure guess, so
it is the first thing the success measures have to instrument, not a number to plan against.

---

## 9. What must never be claimed

**The five banned phrasings from §5, as a checklist:**

- [ ] No *"X% of users"* anywhere
- [ ] No accuracy claim — it is inter-model agreement, and no human labelled the set
- [ ] No severity, outcome or damage claim — severity was dropped
- [ ] No ranking within the tied top four
- [ ] No cited-research number blended into one of our counts
- [ ] No percentage computed on the survey

**The four locked constraints. Any solution or success slide must clear all four:**

| Constraint | Where it comes from | What it rules out |
|---|---|---|
| **No monetary incentive** | The brief's second hard constraint | Discounts, coupons, cashback. A price-drop *alert* is allowed — it changes *when* someone is told something, not *what they pay* |
| **Resolve it inside one session** | The 30-day clock starts at the save | Anything whose answer arrives days later — a friend's reply, a restock, a trip to a shop |
| **Do not weaken the return safety net** | 10 of 19 read the policy *before* deciding to buy | Trading return generosity for fit confidence. The policy is working, not failing |
| **Do not promise a returns reduction** | The 496,365-item study | Claiming fewer returns as a benefit. It must be measured, never assumed |

---

## 10. Build, render and check

```bash
# 1. edit deck/deck.html and/or deck/deck-playful.html
# 2. render (macOS path shown; any Chromium works)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$PWD/deck/deck.pdf" "file://$PWD/deck/deck.html"

# 3. prove the rules
python3 deck/check-deck.py            # both decks, plus the palette contract
python3 deck/check-deck.py deck/deck.html   # or just one

# 4. compare palettes
python3 deck/make-samples.py          # writes deck/samples/*.pdf
```

**What the checker enforces (a failure blocks):** ≤10 slides · no font-size below 18.67px anywhere,
including the `:root` tokens · the name and handles absent · no GitHub link · none of the banned
phrasings · no stale survey base · and the **full palette contract**, including the colour-blind
separation.

**A warning is not a failure** — it flags a line worth re-reading, such as a sentence that could be
read as ranking one of the tied four.

**Then look at every page.** Slides clip silently. The checker cannot see layout.

**Two checks only a human can do:**

1. **Open both PDFs and click every link in a private browser window with no account.** Today that
   is the published findings page and the survey responses; the prototype link joins them at
   slide 8. Brief rule 7 requires the reader to have access, and a private link fails the
   deliverable however good the work is.
2. **Set the survey responses sheet to link-viewable.** It is anonymous — the columns are a
   timestamp and the answers, with no name or email — so this is a sharing setting, not a
   redaction job.

---

## 11. Decisions already taken — do not reopen

| | Decision |
|---|---|
| **Structure** | Set against four decks graded top of this cohort — the same brief for a different product. Adopted: market context and a *why now* · the six-box problem-framing canvas · an engine-versus-research verdict table · behaviour personas with illustrated avatars · opportunity sizing labelled as illustrative · a phased rollout folded into the risks slide · a section nav strip |
| **Not copied** | A monetisation slide — no room at ten, and the brief bans monetary incentives to users. And bundling the fellowship certificate as page 1: two of the four did it, and it puts the fellow's name in the deck, which rule 1 forbids |
| **Font** | 14 is the body floor, not the only size (§1) |
| **Format** | Authored as HTML, printed to PDF. The rules a marker checks become verifiable by reading the file. Cost: no in-browser commenting |
| **Palette** | A contract, not a brand (§3). Any palette clearing it is allowed |
| **Two decks** | One submission, one conversational, same content. Cost: two files to update; the copy is kept parallel slide-for-slide so it stays a copy pass |
| **Personas** | Behaviour plus a first name. No invented demographics (§7) |
| **Market context** | Added as cited research in its own tier, never as our own numbers. The Indian return-rate literature is context for why fit doubt is real — **never evidence that this solution lowers returns** |
| **Price framing** | The deck does not claim price was our prediction; no dated prior exists |
| **Beauty** | Cut to one footnote clause. The brief is fashion-only |
| **Voice** | `deck/deck.html` carries no first person — no *we*, *our*, *us* on any slide (§4) |
| **Internal tags** | `[assumed]` is repo shorthand and never appears on a slide. Say what it means instead: "product judgement, not a measured Myntra result" |
| **Slide 1** | The decomposition is drawn as a **horizontal equation** — six named terms joined by `×`, each tagged measured or not measured — never as an arrow funnel |
| **Eyebrows** | The small line above each title names the subject only — *The solution, and why this one*. No "Part 3 ·" prefix: the assignment's part numbers are the marker's map, not the reader's |
| **Slide 7 RICE** | The Drawer is **Fit Watch's own first layer, not a rival**, and the slide says so. Scoring a proposition against its own shippable slice is the point — build the whole thing, or just the half that works in one session — and without that line the table reads as two names for one idea |

---

## 12. Provenance

For anyone who also has the repo. **Nothing above depends on these** — the spec is written to stand
on its own.

| Claim | Where the working lives |
|---|---|
| The brief and its rules | `docs/assignment_brief.md` |
| Engine method, funnel, validation | `docs/architecture.md`, `analysis/` |
| The ranked reasons | `analysis/ranked-table.csv` |
| Rival explanations and banned phrasings | `analysis/hypothesis.md` |
| The six-step decomposition | `synthesis/metric-decomposition.md`, `synthesis/metric-tree.mmd` |
| The engine diagram | `synthesis/engine-pipeline.mmd` |
| Survey coding and every count | `research/survey/findings.md`, `research/survey/responses.csv` |
| Why this problem, and why not the others | `synthesis/problem-selection.md` |
| The problem defined | `synthesis/problem-definition.md`, `synthesis/problem-statement.md` |
| Solution space and the four constraints | `synthesis/solution-options.md` |
| The sizing arithmetic | `synthesis/opportunity-sizing.md` |
| Cited research and market context | `research/track-b-findings.md` |
| Every decision, dated | `docs/open-decisions.md` |
| Execution order | `ROADMAP.md` |

**Live links used on the deck**

- Published findings page (Deliverable 1): <https://claude.ai/code/artifact/98b675c1-9efd-4d50-96ff-fdefcbc899ad>
- Survey responses: <https://docs.google.com/spreadsheets/d/1e6UKDGZV2g3t2K7Z7Isqvxsr5JFM9He9w_ju5XdQkJw/edit>
- Prototype: <https://myntra-wishlist-q4em.vercel.app/>

The prototype has been checked logged out. The findings page and survey sheet still need the same
private-browser access check before submission.
