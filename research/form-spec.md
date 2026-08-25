# Part 3 — Google Form spec

**Status: draft, not yet fielded.** Written 25 Aug 2026. **v2, 25 Aug 2026 — every word a
respondent actually reads was rewritten for a non-technical audience.** The method, the
branching, the codes and the reporting rules are unchanged; only the language changed.

Replaces live interviews for Part 3, on a time constraint. The interview guide it was
derived from is kept at `research/interview-guide.md` — unchanged, because if time opens up
later, 4 conversations beat 40 form responses and we should go back to it.

Reads alongside `analysis/handoff-to-part-3.md` (what Part 3 must test),
`analysis/segments.md` (the five behavioural segments) and
`.claude/skills/discovery-interview-prep/SKILL.md` (the bias gate applied below).

---

## 1. What this form can and cannot do — read before building it

We are running a survey where the method called for interviews. That is a real downgrade and
it is declared here rather than discovered by a panel.

The skill we are using as a quality gate says so itself, twice, in its own words:

> *"Not surveys at scale: Deep qualitative interviews (5-10 people), not broad surveys (100+ people)."*

> *Pitfall 3 — "Interviewing the wrong people. Symptom: interviewing friends, family, or people
> who don't experience the problem. Consequence: polite feedback, not real insights."*

Distribution is WhatsApp and personal sharing, so both warnings land on us directly.

| What breaks | Consequence |
|---|---|
| **No follow-ups.** "What happened next?" is where interview evidence comes from | We get first answers only. First answers are the socially easy ones |
| **Options prime.** A checklist of our own drivers hands people our answers | Handled by ordering — free text first, checklist later, the two never counted together |
| **Stories become labels.** People type "price", not the story that shows it was fit anxiety | Q5 is written to force a story, with a minimum length |
| **Friends are polite.** A personal network answers to be helpful | Stated as a limitation; the form never mentions Myntra as *our* subject |
| **Self-selected.** People who care about shopping answer shopping forms | Never "X% of users" — always "X of N respondents" |

**What we gain:** volume. 30–40 responses instead of 5. That buys pattern-spotting the
interviews could not, and costs the depth the interviews would have had.

**What Part 3 can no longer do.** The handoff carries four rival explanations. A form can
only partly adjudicate them:

| | Testable by this form? |
|---|---|
| **H1** — returns underwrite everything | **Weakly.** Q13 asks whether the return policy is checked *before* deciding — a real signal, but no probing |
| **H2** — the blockers are independent, no hierarchy | **Yes, partly.** Q10 forces a single "mattered most" against Q9's multi-select |
| **H3** — it's an information problem | **Weakly.** Q6 asks what would have had to happen |
| **H4** — it's platform trust, not the product | **Barely.** Needs "same item, different app" probing that a form cannot do |

Say this in the deck. A form that quietly claims to have tested four hypotheses is worse
than one that names the two it actually reached.

---

## 2. The rule the whole form is built around

**Question 5 is the only unprompted evidence in this form.** Everything from Section 5
onward is prompted — we showed people a list and they ticked things on it.

- Unprompted and prompted answers are **coded separately, reported separately, and never
  added together**.
- The headline finding comes from Q5. The checklist is context around it.
- If Q5 and Q9 disagree — people write "too expensive" in the box but tick "wasn't sure it
  would fit" on the list — **that gap is the most interesting result in the form**, and it is
  exactly the gap the scraped corpus predicted. Report it loudly.

**A limitation you cannot engineer away:** Google Forms lets respondents press Back. Nothing
stops someone reading the Section 5 checklist and returning to rewrite Q5, and the response
sheet will not show that they did. Section ordering makes priming *unlikely*, not impossible.
State it; don't claim a lock the tool doesn't have.

---

## 3. Form structure

Eight sections. Google Forms branches only from multiple-choice and dropdown questions, so
every branch below hangs off one.

The left column is our internal name for the section. The **title respondents see** is
deliberately duller and friendlier — nobody should be able to guess what we're testing.

| § | Title respondents see | Our name for it | Qs | Primes? |
|---|---|---|---|---|
| 1 | *(intro text, no title)* | Intro + consent | — | — |
| 2 | About your online shopping | Qualify + split off the control group | Q1–Q3 | No |
| 3 | One thing you didn't buy | **The open box — the real evidence** | Q4–Q7 | **No** |
| 4 | What you usually do | Behaviour → assigns a segment, branches | Q8–Q9 | Mildly |
| 5 | A few things people have told me | The prompted checklist | Q10–Q11 | **Yes, by design** |
| 6 | Waiting for a sale | Price-watch counter-test | Q12–Q14 | Yes |
| 7 | Things you might already do | Workarounds | Q15–Q16 | Yes |
| 8 | Last two questions | Close | Q17–Q18 | — |

---

## 4. The questions

Type is marked on every one. `[OPEN]` = free text, `[SINGLE]` = one choice, `[MULTI]` = tick
all, `→` = branching.

### 4.0 The wording rules these questions follow

The people filling this in are friends and friends-of-friends, not researchers. Anything that
reads like a form from a company gets abandoned halfway. So:

| Rule | Why |
|---|---|
| Never use our vocabulary — no *blocker, driver, friction, hesitation, purchase intent, respondent, research study* | These are our words for the problem. A shopper has never used any of them |
| Say the thing a shopper would say — *sold out*, *on sale*, *came damaged*, *didn't look like the photos* | Familiar words get honest answers; formal words get careful ones |
| Short questions. One idea per question. No sub-clauses | A question that needs re-reading gets skipped |
| Contractions and a normal human tone — *didn't*, *I'm*, *any idea why not?* | It should read like a person asking, because it is |
| No compliment-fishing and no jargon in the options either | The option list is where people spend most of their reading |
| Every "none of these" option is written as genuinely fine to pick | Otherwise people tick something to be helpful, and we've manufactured data |

**One thing not to fix:** the questions are plain, but the *ordering* is doing invisible work
(open box before checklist). Rewriting for friendliness must never move a section.

---

### Section 1 — Intro (no questions)

> **Clothes you saved but never bought**
>
> A few questions about shopping for clothes online. Takes about 4 minutes.
>
> There are no right or wrong answers and nothing here is a test — I just want to know what
> you actually did, not what you think you should have done.
>
> I'm not asking for your name. I might quote a line or two somewhere, without saying who
> said it.

*Kept out on purpose: what this is for. No "college project", no "product management
student", no "research study", no mention of Myntra. Naming a purpose buys goodwill and
completions — people finish a form when they know someone needs it — and we are choosing to
spend that, because a stated purpose invites people to answer towards it. The title is doing
the persuading instead: it names a thing everyone recognises about themselves.*

*What could **not** be cut: the line about quoting. Nobody can be quoted, even
anonymously, without having been told it might happen before they typed. That sentence is the
consent, and it stays in whatever the intro becomes later.*

*Watch for: with no purpose named, the form leans slightly towards reading as marketing.
If completion rates come in low, the fix is a one-line WhatsApp message alongside the link
("doing a small project, would really help") — carried outside the form, where it can't
colour the answers.*

*Form settings: collect email addresses **OFF**. One response per person **OFF** (it forces a
Google login and costs you completions). Progress bar **ON**.*

---

### Section 2 — About your online shopping

**Q1.** In the last 6 months, have you bought any clothes, shoes or accessories from an app
or website? `[SINGLE]`
- Yes
- No → **ends the form** ("No worries — thanks for opening it! This one's only for people who
  shop for clothes online.")

*The exit message matters. A blunt "you don't qualify" is how you lose the person who would
have forwarded it to five others.*

**Q2.** Which ones do you use? Tick all that apply. `[MULTI]`
- Myntra · Ajio · Amazon · Flipkart · Nykaa Fashion · Meesho · The brand's own app or website ·
  Something else

*Deliberately not Myntra-only. Naming one platform in question 2 tells everyone what the
survey is about and colours every answer after it.*

**Q3.** Do you ever save things to your wishlist or cart and then not buy them? `[SINGLE]` →
- Yes, all the time → Section 3
- Yes, sometimes → Section 3
- Rarely → Section 3
- No — if I save it, I buy it → **Section 4** *(skips the open box — nothing to describe)*

*"Wishlist or cart" instead of "save or wishlist": everyone knows what a cart is, and saving
to the cart with no intention of checking out is the commonest version of this behaviour.*

*→ This branch is the control group. People who don't hesitate are the ones who tell us
whether the four hypotheses are about shopping in general or about hesitant shoppers only.
The interview guide had to recruit them deliberately; the form gets them free. Tag them
`control` in the sheet.*

---

### Section 3 — One thing you didn't buy

*Section description, shown above the questions:*

> Think of **one particular thing** you saved and didn't buy — not shopping in general. One
> real example helps me far more than a general answer.

**Q4.** What was it? `[OPEN — short answer]`
*Placeholder: "e.g. a black kurta, running shoes, a denim jacket"*
Required. Its job is to anchor the next answer to one real item instead of a general opinion.

**Q5.** **So — why didn't you buy it?** Tell me like you'd tell a friend. `[OPEN — long answer]`
Required. **Response validation: minimum 40 characters**, with the custom error message set
to: *"A line or two more, please — the details are the useful bit!"*

> ⚠️ **This is the single most important question in the form.** It is the only place
> respondents answer before seeing any of our categories. If you cut questions for length,
> every other question goes before this one does.
>
> Two wording choices carry weight here. **"So — why didn't you buy it?"** reads as a friend
> asking, not a form demanding. And Google Forms' default validation error is *"Must be at
> least 40 characters"*, which reads like being told off by a machine — the custom message
> above is the difference between someone typing a bit more and someone closing the tab.

**Q6.** What would have made you actually buy it? `[OPEN — long answer]`
Required. Tests H3 — if people describe information they were missing, that supports it; if
they describe something no listing could have told them, it weakens it.

*Was: "What would have had to happen for you to buy it?" — grammatically fine, but nobody
speaks like that, and abstract phrasing gets abstract answers.*

**Q7.** Did you end up buying something similar somewhere else? `[SINGLE]`
- Yes, from a different app or website
- Yes, from an actual shop
- No, I didn't buy anything like it
- I bought that same thing later

*Separates a lost sale from a delayed one. The corpus could not measure this: 92 of 100
mentions state no outcome at all.*

---

### Section 4 — What you usually do

**Q8.** When you save something and don't buy it straight away, what usually happens?
`[SINGLE]` →
- I wait for it to go on sale → *Section 5* — tag `price-watcher`
- I go looking for reviews, photos, or what other people said → *Section 5* — tag `researcher`
- I try to see it in a shop first → *Section 5* — tag `offline-verifier`
- I've had a bad experience before, so I take my time → *Section 5* — tag `burned-buyer`
- I just stop wanting it → *Section 5* — tag `cooling-browser`
- None of these

*These are the five behavioural segments from `analysis/segments.md`, in plain words —
"I've had a bad experience before" rather than "burned buyer", which is our label, not a
sentence anyone says. It sits **after** the open box on purpose. Placed before it, it would
have named four of our drivers to every respondent before they wrote a word. Note the honest
limit: this is a self-reported segment, where Track A's was inferred from behaviour described
in a real post — they are not the same measurement and should not be pooled.*

**Q9.** Has an online clothes order ever gone wrong for you? Tick all that apply. `[MULTI]`
- The wrong item came · It came damaged or looked used · It looked nothing like the photos ·
  It felt fake, not the real brand · The refund took forever, or never came · Never had a
  problem

*Every option is now a sentence about a thing that happened, not a category name
("Damaged or used" → "It came damaged or looked used"). People recognise events; they have to
translate categories.*

---

### Section 5 — A few things people have told me

*Section description:*

> Here are some things other people have mentioned. Tick anything that's been true for you —
> and if none of it is, that's a perfectly good answer too.

**Q10.** Thinking of times you saved something and didn't buy it — which of these were true?
Tick all that apply. `[MULTI]`
- I wasn't sure it would fit
- I wasn't sure how it would look on me
- I wasn't sure about the quality or the fabric
- The photos or the description didn't feel trustworthy
- I thought it might be a fake
- I wasn't sure I could return it without a hassle
- Something had gone wrong with an order or a refund before
- I was waiting for a sale
- I couldn't tell if it was worth the price
- My size or the colour I wanted was sold out
- I just stopped wanting it
- None of these

*Eleven of the fourteen drivers from `analysis/codebook.md`, in plain words. Order them as
written — not by our ranking. Listing our top driver first invites people to tick the first
thing they see.*

*Wording note: "I wasn't sure I could return it without a hassle" beats "I wasn't confident I
could return it easily if it was wrong" — same meaning, half the reading, and "hassle" is the
word people actually use about returns.*

**Q11.** Of the ones you ticked, which **one** mattered most? `[SINGLE]`
*Same eleven options, plus "Honestly, all of them".*

*Google Forms cannot populate this from Q10, so the list repeats. Q11 is the closest this
form gets to testing **H2** (are the blockers independent, or does one gate the others). A
large "honestly, all of them" share is itself evidence for H2 — so that option is worded to
feel like a legitimate answer rather than a cop-out, otherwise people force a choice they
don't have and we read false hierarchy into the data.*

---

### Section 6 — Waiting for a sale

**Q12.** Have you ever waited for a sale on something you'd saved? `[SINGLE]` →
- Yes — and I bought it when the sale came
- Yes — but I never got around to buying it → *Q13*
- Yes — but by then I'd bought something else
- No, I don't really wait for sales → *skips to Section 7*

> **This is the question that decides whether the price-alert idea is worth anything.** Driver
> 14 (*desire faded / wrong moment*) says the wanting evaporates while people wait. If most
> people pick option 2 or 3, an alert fires at someone who has already stopped caring, and the
> feature is dead on arrival. If most pick option 1, waiting is real intent and the alert has
> something to work with. Either answer is a finding.

**Q13.** That time you waited and didn't buy — any idea why not? `[OPEN — long answer]`
*Optional.*

*"Any idea why not?" rather than "do you remember why not?" — it gives people permission to
be vague, and a vague real answer beats a skipped question.*

**Q14.** Say an app let you pick a price for something you'd saved, and messaged you the
moment it dropped to that price. Would you use it? `[SINGLE]`
- Yes · Maybe · No · I already use something like this

> ⚠️ **The weakest question in the form, kept deliberately.** It asks people to predict their
> own future behaviour about a thing that doesn't exist, and people are generous about those.
> **Never report Q14 alone.** Report it against Q12: what someone did the last time they
> waited is worth more than what they say they'd do next time. If Q14 says "yes" and Q12 says
> they never bought, believe Q12.

---

### Section 7 — Things you might already do

**Q15.** Which of these have you actually done? Tick all that apply. `[MULTI]`
- Ordered two sizes, planning to return one
- Read the return policy *before* deciding to buy
- Looked for photos from real buyers instead of the brand's photos
- Tried something on in a shop, then ordered it online
- Asked a friend or someone at home before buying
- Kept track of my size in different brands (M in one, L in another)
- Checked the price on another app
- Bought something else because the one I wanted was sold out
- None of these

*Eight workarounds, all evidenced in Track A (`analysis/workaround-themes.md`). Part 4 of the
brief asks for these directly. **"Read the return policy before deciding" is the strategic
one** — if returns are a decision aid rather than an after-sales process, the return policy is
a pre-purchase conversion lever, which is a different product problem from how it's usually
treated. It is also this form's only real read on **H1**. Keep the italics on *before*: the
whole finding hinges on the timing, and without emphasis people read it as "did you ever check
a return policy", which everyone has.*

**Q16.** Anything else you do to make sure before you buy, that isn't on that list?
`[OPEN — long answer]` *Optional.*

---

### Section 8 — Last two questions

**Q17.** Anything about buying clothes online that I should have asked about and didn't?
`[OPEN]` *Optional.*

**Q18.** If you're up for a 10-minute chat about this sometime, drop your number or email.
Totally optional. `[OPEN — short answer]` *Optional.*

*"A 10-minute chat" rather than "a 10-minute follow-up call" — one sounds like a favour for a
friend, the other sounds like being scheduled. Q18 is how a handful of real conversations get
recovered later. Even 3 calls on top of 35 form responses would move Part 3 from "survey" to
"survey plus interviews", which is a materially stronger claim.*

---

## 5. Two absences to watch

Track A found **1 mention** of buying for a specific occasion and **0 mentions** of asking
someone else's opinion, across 191 fashion mentions. Both are covered here — asking a friend
sits in Q15, and Q17 catches occasion if it matters to anyone.

If either comes back common in the form, the corpus **under-counted** them: people write
public reviews to complain, not to narrate asking their sister whether a dress suits them.
That would be a finding about our instrument, and it gets stated, not quietly patched.

---

## 6. Distribution and what it costs us

**Channel:** WhatsApp and personal sharing.

| | |
|---|---|
| **Who this reaches** | Kaustubh's personal network — likely metro, English-reading, 22–40, skewed by who happens to be in his contacts |
| **Who it misses** | Tier-2 and tier-3 cities, non-English speakers, and — critically for fashion — a base that skews female, if the contact list doesn't |
| **The bias this creates** | Friends answer to be helpful. Expect politeness, agreeable ticking, and under-reporting of anything embarrassing (which is exactly where fit anxiety lives) |
| **Mitigation, partial** | Ask 5–10 people to forward it onward. A friend-of-a-friend has no reason to be kind to you |

**Wording for the deck and the results page, verbatim:**

> Part 3 was run as a self-completed form distributed through the researcher's personal
> network, not as recruited interviews. Respondents self-selected. Findings are reported as
> counts out of N respondents and are **not** generalisable to Myntra's user base.

**Target:** 30 responses. Below 15, report counts with no breakdowns at all — a segment split
on 12 people produces cells of three, which is decoration, not evidence.

---

## 7. Reporting rules

Unchanged from the handoff, plus one that is specific to running a form.

- **Counts, never percentages of users.** *"11 of 34 respondents said…"* Never "32% of users".
- **Q5 and Q10 never appear in the same table.** Unprompted and prompted are different
  strengths of evidence and pooling them destroys both.
- **Interview/form findings never share a table with Track A counts or Track B citations.**
  Three tiers, visibly separate: quantified (ours, with a denominator), cited (theirs, with
  their n), qualitative (this form, with its N and its recruitment method stated).
- **No sentence blends two tiers.**
- **Q14 is never reported without Q12 beside it.**
- **Record disagreement with the ranked table loudly.** If the form contradicts Track A, that
  is the result — the two methods were run precisely so they could disagree.

---

## 8. Coding the responses

**Q5 first, and blind.** Read all the free-text answers and code them **before** opening
`analysis/ranked-table.csv`. Write down the themes you see. Then compare.

Reading the ranked table first makes it nearly impossible to see anything that isn't already
in it — and the whole reason for running a second method is to catch what the first one
missed.

Code each Q5 answer against `analysis/codebook.md` so the two methods speak the same language,
but allow a **`new`** code for anything the codebook has no home for. A `new` code appearing
three or more times is a finding in its own right and goes in the deck.

---

## 9. Quality gate — from the skill, applied to this form

`.claude/skills/discovery-interview-prep/SKILL.md` lists five biases and five success
criteria. Checked against the questions above:

| The skill's rule | This form |
|---|---|
| No leading questions — *"Would you use this?"* → *"What have you tried?"* | Passes except **Q14**, which is knowingly leading and labelled as such |
| No hypotheticals | Passes except **Q14** |
| No yes/no questions — *"Is sizing hard?"* → *"Walk me through it"* | Q5 and Q6 are open and story-shaped. Q1/Q3 are yes/no by necessity — they're screeners |
| No pitching disguised as research | The intro never names Myntra as the subject and never describes a feature |
| No confirmation bias | The checklist comes after the open box; both are coded separately |
| **Specific stories, not generic complaints** | Q4 forces one specific item before Q5 asks why |
| **Past behaviour, not hypothetical wishes** | Q12 and Q15 ask what people did. Q14 breaks this and is quarantined |
| **Patterns across 3+ respondents** | Target N=30 |
| **Be surprised by something** | If nothing in the form contradicts the ranked table, suspect the form, not the corpus |
| **Quote people verbatim** | Q5 and Q13 are the quote sources |
