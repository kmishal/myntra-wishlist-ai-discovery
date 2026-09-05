# Project Context

The orientation doc — what's already decided and what's still open. **Read [`docs/research-programme.md`](research-programme.md) before this one**: it says what the project *is*, and [`ROADMAP.md`](../ROADMAP.md) says what to do next.

Derived from `docs/discovery-engine-spec.md` and the working rules in `CLAUDE.md`. Anything not traceable to those is flagged.

---

## 1. What this project is

A NextLeap Product Management graduation project — a case study on **Myntra** (Indian fashion e-commerce).

**It is a research programme, not an engine.** One question — *after someone saves a fashion item they want, what are they still unsure about, and which of those uncertainties is worth solving?* — answered by four instruments: the metric decomposition, the AI discovery engine, desk research, and the survey. **The AI discovery engine is one instrument inside that programme, not the project itself.** See [`docs/research-programme.md`](research-programme.md).

**The problem being investigated:** users add fashion products to their wishlist and then don't buy them. The work is to find out *why*, using evidence rather than assumption, and to propose a fix.

**Who the output is for:** a hiring panel and a mentor. This is a portfolio artefact — writing quality, reasoning quality and honesty about limitations count as much as being right.

---

## 2. The funnel stage in play

This matters more than anything else here, because it's the easiest thing to get wrong.

| Stage | In scope? |
|---|---|
| User doesn't discover the product | No |
| User discovers it but doesn't want it | No |
| **User wants it, saved it, and still doesn't buy** | **Yes — this is the whole project** |
| User buys and returns it | Not directly (returns may surface as evidence of the same anxiety) |

The wishlist add is proof that desire already exists. So every finding has to explain a **post-desire, pre-purchase** blocker. Any driver that explains why someone didn't want the item is answering a different question and doesn't belong in the output.

---

## 3. The core research question

> After a user has found something they like — what are they still unsure about?

Three sub-questions carry the most weight (from spec §2):

- **Residual uncertainty** — fit, true colour, fabric, sizing, whether it suits them. The actual research question.
- **Off-platform information seeking** — where users go *outside* the app before buying (reviews elsewhere, friends, video, other stores). Least crowded solution space, so the most defensible place to intervene.
- **Intent vs. bookmarking** — is a wishlist save real purchase intent, or just "I like this, someday"? If a large share are bookmarks, the business metric itself is partly mis-framed, and that finding must be stated loudly rather than buried.

---

## 4. Hard constraints

| Constraint | Consequence |
|---|---|
| **No monetary incentives** — discounts, coupons, cashback are off the table as solutions | Price will likely rank high as a *complaint*. It must be split into "can't act on this" vs. "can reduce uncertainty about whether it's worth the money". That split is a finding, not a workaround. |
| Output must go **beyond summary and sentiment** | Prose alone fails the brief. The deliverable is a ranked, quantified table. |
| Deliverable must be **publicly testable** — a working link, logged out | Whatever gets built has to be reachable by someone with no account. |
| No access to Myntra's internal data | Everything is inferred from public conversation. There is no wishlist telemetry (behavioural click/save data). |

---

## 5. Phases

The brief is structured in parts. What's referenced so far:

- **Discovery / AI engine** — mine public conversation, produce the ranked table of abandonment drivers. Spec'd in `docs/discovery-engine-spec.md`.
- **Part 3 — user interviews** — exists to correct for the fact that self-reported reasons aren't real reasons. The engine must hand this phase **two named segment × driver cells** and a specific hypothesis to try to disprove.
- **Part 4 — user workarounds** — asked for directly by the brief. These get extracted *during* discovery analysis, not reconstructed from memory afterwards.

Phase numbering in the source doc is inconsistent ("Phase 03" and "Part 3" both appear). Treated here as the same interview stage — **worth confirming against the original brief.**

---

## 6. Evidence standards

Non-negotiable, and the thing most likely to separate this from an average submission.

- **Every percentage states its denominator.** Format: *"X% of relevant extracted mentions (n=…), from a corpus of …"*. Never "X% of users" — the data doesn't support that claim.
- **Every claim traces to a source row with a URL.** Quotes stay short and attributed.
- **Accuracy is published, not hidden.** The engine's output gets checked against a hand-labelled sample and the agreement figure goes in the deck. A stated 71% beats an unstated 95%.
- **No invented data.** Real numbers get a source; illustrative numbers get labelled `[assumed]`.

---

## 7. Known limitations — state these, don't hide them

Stating these upfront reads as rigour. Hiding them and getting caught reads as sloppiness.

1. **Complaint bias.** Public conversation over-represents extremes. Users who quietly abandoned a wishlist and felt nothing about it are invisible in this data.
2. **Self-report ≠ reality.** Price is the socially easy answer to give. Fit anxiety is the embarrassing one. This gap is precisely what the interviews are for.
3. **Platform skew.** Community forums skew male, English-speaking, metro and tech-forward relative to Myntra's real user base — which skews female for fashion. `[assumed — the gender skew of Myntra's base is not stated in the source doc]`
4. **Talk, not behaviour.** No telemetry. Everything is inference from what people wrote, not what they did.

---

## 8. What's still open

Decisions not yet made, or not recorded anywhere in this repo:

- **The exact business metric.** The spec refers to "the stated business metric" without restating it. Presumably wishlist-to-purchase conversion — **needs confirming from the original brief.**
- **The corpus.** Which sources, what volume, what time range, how collected. Nothing recorded yet.
- **Segment definitions.** The output must break down by segment, but no segment scheme exists yet.
- ~~**Architecture and tooling.**~~ Decided — see `docs/architecture.md`. Two tracks: systematic collection for the quantified table, desk research for the questions public talk can't answer.
- ~~**Prototype scope.**~~ Decided and built: **WhatsApp Fit Watch**, a layered Myntra feature that
  shows size-specific evidence immediately and offers one requested alert if meaningful new
  evidence arrives within 30 days. Live and checked logged out at
  <https://myntra-wishlist-q4em.vercel.app/>.

---

## 9. Where things live

| Folder | Contents |
|---|---|
| `ROADMAP.md` | The execution order — every step from here to submission. Start here |
| `synthesis/` | The thinking — metric decomposition, problem choice, problem definition, solution, metrics, risks |
| `research/` | The evidence instruments — `survey/` (form spec, responses, findings), Track B plan and findings, probe notes |
| `analysis/` | Track A's workings — codebook, coded mentions, ranked table, validation, hypotheses, handoff |
| `data/` | Raw and cleaned corpus, collection notes |
| `docs/` | This file, the programme overview, the discovery engine spec, the architecture doc, the glossary |
| `docs/publish/` | The published results page — Deliverable 1 |
| `prototype/` | The built WhatsApp Fit Watch MVP, its decision boundary, logic, tests and standalone bundle |

**Never move or rename anything under `analysis/`, `data/` or `docs/publish/`.** The published page embeds 10 method files verbatim and cites ~37 by exact path; `scripts/sync_publish.py` verifies them.

---

## 10. The published link — Deliverable 1

**https://claude.ai/code/artifact/6562a304-830b-483d-8051-67721319eda6**

Source file: `docs/publish/saved-not-bought.html`. Republishing that same path from Claude
Code updates the page in place and keeps this URL.

Package 2 (Auditable), per `open-decisions.md` D1. Five sections: the 12-stage pipeline,
the findings with denominators, an audit trail over all 435 coded mentions with a working
source link on every one, a blind-label game over 20 held-out mentions, and every method
file published in full.

**One thing still to do by hand:** artifacts are **private until shared**. The brief asks
for a link testable *logged out*, so the page has to be shared from its own share menu
before it meets that bar, and then opened in a logged-out browser to confirm. That check
has not been done — it needs a human with a browser.

## 11. Working artefacts from the Stage 4–5 review (3 September 2026)

Two published pages built while reviewing the problem choice. **Neither is a graded
deliverable** — Deliverable 1 is the results page in §10. These are reading material for the
deck, and they are recorded here so the URLs are not lost with the session that made them.

| Page | What it holds | URL |
|---|---|---|
| **The Four-Way Tie** | All 14 blockers in one chart with the top four bracketed as inseparable; the say-versus-choose gap; what people do instead | <https://claude.ai/code/artifact/6084ec00-9eaf-45d7-a802-0d4703342ad3> |
| **Three Unanswered Questions** | The merged top-three report — why items get saved, the three problems, the full derivation from 14 blockers down to 3, and the open decisions | <https://claude.ai/code/artifact/d8e22898-45b5-412c-81fe-6bb8684b670a> |

Both are **private until shared**, exactly like the page in §10. Neither has been verified
logged out.

**Unresolved, and it matters before any republish:** §10 names
`docs/publish/saved-not-bought.html` as the source of the live link, but
`scripts/sync_publish.py` defaults to `docs/publish/saved-not-bought-v2.html`. Both files
exist and both were re-synced on 3 September 2026, so they agree — but which one sits behind
the live URL has not been established.

---

Plain-English definitions of any unfamiliar term: `docs/glossary.md`.
