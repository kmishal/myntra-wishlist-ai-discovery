# Part 3 — Interview guide

**Status: superseded for now, kept deliberately.** Written 25 Aug 2026 from Track A (our own
scraped corpus) and Track B (published research) only. No interviews were conducted.

**Part 3 is being run as a self-completed form instead, on a time constraint — see
`research/survey/form-spec.md`.** This file is not deleted: if time opens up, four real
conversations beat forty form responses, and the form cannot ask a follow-up question.

Reads alongside `analysis/handoff-to-part-3.md` (what to test), `analysis/hypothesis.md`
(the four rival explanations in full) and `analysis/segments.md` (the five behavioural
segments).

---

## 1. Why this guide is shaped the way it is

Track A and Track B are **quantitative** — they count what people wrote. This phase is
**qualitative** — it listens to how people actually decide. The two are allowed to
disagree, and if they do, that disagreement is the most valuable thing this project
produces. It is not a failure to be smoothed over.

That creates a real tension, and the guide resolves it deliberately:

| Risk | How this guide handles it |
|---|---|
| **Priming** — naming our drivers puts our answers in the interviewee's mouth | The first two-thirds of every interview never names a driver. Only stories are asked for |
| **Blindness** — running fully open means we learn nothing about whether our ranked drivers hold up | The last third asks about specific drivers, but only ones that never came up on their own |

**The rule that makes this work: every answer is logged as either *unprompted* or
*prompted*.** An unprompted mention is evidence. A prompted mention is much weaker — the
person may simply be agreeing with the interviewer. If the two get mixed in the write-up,
the whole phase is worthless.

---

## 2. Who to interview

**Six people.** Three profiles. Screen on **what someone did**, never on what they think.

| # | Profile | Screener question that qualifies them |
|---|---|---|
| 1–2 | **Burned buyer** | *"Has an online clothing order ever gone wrong for you — wrong item, damaged, fake, or a refund that didn't arrive? Tell me in one line what happened."* Qualifies only if they can name a specific incident |
| 3–4 | **Researcher** | *"Before buying clothes online, do you look anything up outside the app? What did you last look up?"* Qualifies only if they name a real thing they checked |
| 5 | **Size-and-fit hesitator** | *"Have you saved a clothing item and not bought it because you weren't sure it would fit?"* |
| 6 | **The control — an easy buyer** | *"Do you generally buy clothes online without much hesitation?"* Qualifies if they say yes |

**Profile 6 is not optional.** If all four hypotheses are only tested on hesitant shoppers,
every hypothesis will look supported and we will have learnt nothing.

**Do not recruit a price-watcher profile.** Waiting for a better price is 33 mentions
overall but only **5 in fashion (2.6% of 191 fashion mentions)** — in our corpus it is
largely a beauty-products pattern. It is a probe for everyone (§5), not a recruiting slot.
See `docs/open-decisions.md` C7.

---

## 3. What we are trying to break — interviewer's eyes only

**Never read these out. Never ask which one is true.** They are here so the interviewer
knows what to listen for.

| # | Claim | Dies if you hear |
|---|---|---|
| **H1** | Returns underwrite everything — other doubts are only bearable while returns are trusted | Someone with fit or quality doubts buying anyway while distrusting returns |
| **H2** | The blockers are independent — four separate fixes, no hierarchy | One doubt described as gating the others |
| **H3** | It's an information problem — the listing can't convey the physical item | Doubt surviving after the information was complete |
| **H4** | It's platform trust, not product doubt — about Myntra, not the item | The same doubts on retailers they say they trust |

**The discipline:** these killing conditions are written down *before* any interview. If
after the fact you find yourself deciding what would have counted as disconfirmation, the
test has already failed.

---

## 4. The interview — 45 minutes

### Opening — 4 min

> "I'm a student researching how people shop for clothes online. There are no right
> answers and I'm not testing anything — I'm just interested in what you actually did.
> I'll ask about specific times rather than opinions in general. Can I record this so I
> don't have to take notes? It stays with me and your name won't appear anywhere."

Then a warm-up that costs nothing:

- *"What's the last clothing item you bought online? Walk me through it."*

### The story — 20 min, no driver ever named

This is the core. Get to **one specific saved-and-not-bought item** and stay there.

1. *"Do you save or wishlist things when shopping for clothes? Show me your list if you're
   comfortable."* — screen-share is gold; the list itself is the interview.
2. *"Pick something on there you haven't bought. Tell me about the day you saved it."*
3. *"What were you going to do with it?"* — listens for intent vs. bookmarking.
4. *"What happened after you saved it?"*
5. *"What would have had to be true for you to buy it that day?"*
6. *"Have you bought anything similar since? Where from?"*
7. *"Tell me about the last time you did buy something you'd saved. What was different?"*

**Follow-ups to use constantly, and almost nothing else:**
*"What happened next?"* · *"What did you do right then?"* · *"Say more about that."* ·
*"When was that?"* · silence.

**Listen for, and mark in the notes:**
- Whether one doubt is described as gating others → H2
- Whether returns come up before or after the decision → H1
- Whether they say the doubt would go away with better information → H3
- Whether they name a retailer where they hesitate less → H4

### The prompted probes — 15 min, back half only

**Only ask about a driver that has not already come up on its own.** Mark every answer
here `prompted` in the notes.

| Probe | Ask | Why |
|---|---|---|
| Size & fit | *"How do you work out your size in a brand you haven't bought before?"* | 27 fashion mentions (14.1%) — the biggest driver about the item, not the platform |
| Returns | *"Do you ever check the return policy? At what point?"* | Tests H1. If *before* deciding, returns are a conversion lever, not an after-sales process |
| Quality | *"How do you judge whether something's well made from a listing?"* | 28 fashion mentions (14.7%) |
| Fulfilment | *"Has an order ever arrived wrong or late? What changed after that?"* | 24 fashion mentions (12.6%) |
| Price-watching | *"Have you ever waited for a sale on something you'd saved? What happened when the sale came?"* | See the counter-test below |
| Asking someone | *"Do you ever ask anyone before buying clothes online? Who, and when?"* | Track A found **0 mentions** of this in 191. If it comes back rich, our instrument missed it |
| Occasion | *"Have you bought something for a specific event? What was different?"* | Track A found **1 mention**. Same test |

**The price-watch counter-test — ask it, it matters.** Driver 14 (*desire faded / wrong
moment*) says the wanting evaporates while people wait. If that is right, a price-drop
alert fires at someone who has stopped caring, and the feature we are considering is
worthless. So push past the first answer:

- *"When the sale finally came, did you buy it?"*
- *"If not — do you remember why not?"*
- *"If Myntra let you set a price and told you when it hit — would you have used it? Have
  you used anything like that elsewhere?"*

Treat the last one as the weakest kind of evidence: it is hypothetical, and people are
generous about features that don't exist yet. What they did on a past sale is worth more
than what they say they would do.

### Workarounds — woven in, not a separate section

Part 4 of the brief asks for these directly. All are already evidenced in Track A; the
interview's job is to find out **which are common, which are costly, and which the shopper
would give up if the platform did the job instead.**

1. Private per-brand sizing map — *"How do you know your size in a new brand?"*
2. Customer photos over product photos — *"Whose photos do you actually look at?"*
3. Return policy checked before buying — *"Before or after you decide?"*
4. Ordering two sizes as a fitting room — *"Have you ordered two sizes on purpose?"*
5. Store first, buy online after — *"Have you tried something on and bought it elsewhere?"*
6. Accepting a substitute — *"What do you do when it's out of stock?"*
7. Known brands as a quality shortcut — lower priority
8. Price-checking a competitor — lower priority

For each one they confirm: **"How much hassle is that?"** and **"Would you stop doing it if
the app did it for you?"**

### Closing — 4 min

- *"Is there anything about buying clothes online I should have asked and didn't?"*
- *"Anyone else you'd suggest I talk to?"*

---

## 5. What not to do

These are the standard failure modes. Each one silently manufactures the answer.

| Don't | Why | Instead |
|---|---|---|
| *"Was it because you weren't sure about the size?"* | Hands them our answer | *"What stopped you?"* |
| *"Would you use a feature that…?"* | People are generous about things that don't exist | *"What did you do last time?"* |
| Explain the project or the feature idea | Turns the interview into a pitch; they start being helpful | Stay a student who is curious |
| *"Do you find sizing frustrating?"* | Yes/no question, leading, invites agreement | *"Tell me about the last time sizing was a problem."* |
| Fill a silence | The best material arrives after four seconds of quiet | Wait |
| Accept "usually I…" | A generalisation is a summary, not evidence | *"When did that last happen? Walk me through it."* |
| Interview a friend without saying so | They will protect your feelings | Note the relationship in the write-up |

---

## 6. Recording and reporting rules

Non-negotiable — these come from spec §3 and the three-tier rule.

- **Counts, never percentages.** *"4 of 6 interviewees checked sizes on another app first."*
  Never "67% of users". Six people cannot produce a percentage.
- **Every finding is tagged `unprompted` or `prompted`.** Prompted findings are reported
  separately and never counted alongside unprompted ones.
- **Interview findings never share a table with Track A counts or Track B citations.**
  Three tiers, visibly separate: quantified (ours, with a denominator), cited (theirs, with
  their n), qualitative (interviews, with a sample count).
- **No sentence blends two tiers.**
- **Record disconfirmation loudly.** If H1 dies, that is the most valuable result available
  here — a mechanism claim killed by six conversations beats four hypotheses left politely
  alive.
- **Record where the interviews contradict the ranked table.** Especially the two absences
  (asking someone, occasion). If those come back rich in conversation, the corpus
  under-counted them, and that is a finding about our instrument — state it, don't patch it.

---

## 7. Per-interview note template

```
Interview #      Date            Profile (burned buyer / researcher / fit / control)
Recruited how    Relationship to me (stranger / acquaintance / friend)

The item they talked about:
When they saved it:
What stopped them:

UNPROMPTED — drivers they raised on their own:
PROMPTED  — drivers I had to ask about:

Workarounds observed (number + how much hassle they said it was):

Evidence for / against H1, H2, H3, H4:

Anything that surprised me / contradicted the ranked table:

Two verbatim quotes worth keeping:
```
