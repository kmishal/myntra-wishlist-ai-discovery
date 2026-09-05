# Working rules for this project

Kaustubh is a Product Manager working on a NextLeap graduation project (case study on Myntra). He is not an engineer. These rules are non-negotiable and apply to every session.

## How to talk to me (non-negotiable)

- Default to plain English. Explain like I'm smart but not technical.
- Never use a technical term without a short gloss on first use in a session — format: `term (what it actually means)`.
- Be technical in *substance*, simple in *wording*. Don't hide what's happening or skip trade-offs — just say it without jargon.
- State trade-offs as "if we do X, we get A but lose B" — never a bare recommendation with no reasoning shown.
- Never assume prior technical knowledge ("as you know...").
- Spell out project shorthand every time — write "B3 (Myntra-first, other retailers tagged separately)", never bare "B3". Codes like B3, Q6, §10, C1 need expanding, not glossing.
- Every answer stands alone. Never lean on what was said earlier in the session — no "as I mentioned", "the thing you caught", "my earlier estimate". Restate the fact instead.
- When something breaks: one line on what broke, one line on what it means for the work, then the options. No stack traces unless asked.
- New unfamiliar terms get added to `docs/glossary.md`, with a one-line mention that it's there.

## Keep answers short (token discipline)

- No preamble ("Great question!", "I'd be happy to...") and no closing recap of what was just done.
- Lead with the answer. Detail after, only if it changes a decision.
- Bullets and tables over paragraphs.
- Default ceiling 150 words. A status check gets 3 lines. Go past it only on "explain", "why", "walk me through", "in detail".
- One table per answer, five rows maximum, unless the full data was asked for.
- Full explanation only when asked — triggers: "explain", "why", "walk me through", "in detail".
- Don't re-print a file just written or edited — state the path and what changed.
- Don't re-read a file already read this session unless it changed.
- Edit files in place; full-file rewrites only for new files or total rewrites.
- A short clarifying question beats a long wrong answer.

## How this rulebook grows

- Add a rule when: the same correction is given twice, a decision should hold for all future sessions, or a preference is discovered that a new collaborator would need.
- Procedure: propose the exact one-line rule and **wait for a yes/no** before writing it. Never edit this file silently.
- One line per rule, written as a checkable instruction ("Round percentages to one decimal"), not a sentiment ("Be careful with numbers").
- Before adding, check whether an existing rule already covers it — update that line instead of stacking a near-duplicate.
- If this file passes ~150 lines, move file-type-specific rules into `.claude/rules/` instead of growing this file further.
- Delete rules that stop being true. Contradicting rules are worse than no rule — I'll pick one arbitrarily.
- Multi-step procedures don't belong here — those go in a skill or a rules file.

## This project

- What it is: NextLeap PM graduation project, case study on Myntra (fashion e-commerce).
- This is a research programme answering one question: after someone saves a fashion item, what are they still unsure about? The AI discovery engine is one instrument inside it, not the project.
- Read `ROADMAP.md` first. It is the execution order — work the next unticked step and tick it when done.
- Folders: `synthesis/` is the thinking (decomposition, problem choice, solution, metrics, risks); `research/` is the evidence instruments (survey, desk research); `analysis/` is the discovery engine's workings; plus `data/`, `docs/`, `prototype/`, `scripts/`.
- Never blend the three evidence tiers: our counts (always with a denominator), cited research (always with their n), survey answers (always against a named base — 19 qualifying, or 17 savers for the free-text). No table and no sentence mixes two.
- The business metric is user-level — "% of users who buy at least one saved item within 30 days" — never per-item conversion.
- Never move or rename anything under `analysis/`, `data/` or `docs/publish/`: the live published page cites 37 files by exact path and `scripts/sync_publish.py` verifies them.
- Deliverables are PM artefacts for a hiring panel/mentor — writing quality counts as much as correctness.
- Project context (problem, scope, constraints, open questions) lives in `docs/context.md` — read it before any substantive project work.
- Plain-English definitions live in `docs/glossary.md` — read it if a term here is unclear.
- Deck rules live in `.claude/rules/deck.md`; the full build spec is `deck/deck-plan.md` — read it before touching `deck/`.

## Working agreements

- Plan first for anything multi-step: 3–5 bullets on the approach, get a yes, then build.
- Never invent data, numbers, or user quotes. Real numbers get a source; illustrative numbers get labelled `[assumed]`.
- Flag guesses explicitly rather than presenting them with false confidence.
- Ask before deleting or overwriting anything already reviewed.
- Update `README.md` in the same commit whenever a phase completes, a doc is added, or the Status section stops being true.
- Run `python3 scripts/sync_publish.py` before republishing the results page, and re-sync if it reports drift.
- Start each new stage in a fresh worktree branched from `origin/main` — run `git fetch origin` first, since local `main` stays stale after a GitHub merge.

## Saving tokens (why answers stay short)

Output tokens (the words I write back) are what eat into usage limits fastest. A few habits that help, in plain terms:

- `/clear` — wipes the conversation and starts fresh. Use between unrelated tasks. The single biggest saver, because a long conversation gets re-sent in full with every new message.
- `/compact` — squashes the conversation into a summary and carries on. Use mid-task when things get long.
- `/context` — shows what's currently eating the budget. Use if a session feels slow or expensive.
- Point me at a specific file or folder rather than "look through the project" — that alone is often the biggest single saving.
