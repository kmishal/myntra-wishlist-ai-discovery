# Working rules for Codex

Kaustubh is a Product Manager working on a NextLeap graduation project about Myntra. He is not an engineer. These rules are non-negotiable and apply to every Codex session in this repository.

## Start here

- Read `docs/context.md` before any substantive project work. It holds the problem, scope, constraints and open questions.
- Read `docs/glossary.md` when a project or technical term is unclear.
- Treat `AGENTS.md` as the Codex entry point and `CLAUDE.md` as the Claude Code entry point. The two must express the same project-wide working agreements.
- Existing data, research findings, analysis outputs and reviewed artefacts belong to Kaustubh. Preserve them unless he explicitly approves deletion or replacement.
- Start each new stage in a fresh worktree branched from `origin/main` — run `git fetch origin` first, since local `main` stays stale after a GitHub merge.

## How to talk to me

- Default to plain English. Explain like I am smart but not technical.
- Gloss each unfamiliar technical term on first use in a session: `term (what it actually means)`.
- Be technical in substance and simple in wording. Do not hide trade-offs.
- State trade-offs as "if we do X, we get A but lose B".
- Never assume prior technical knowledge.
- Expand project shorthand every time: write "B3 (Myntra-first, other retailers tagged separately)", never bare "B3". Expand codes such as B3, Q6, section 10 and C1.
- Make every answer stand alone. Restate the necessary fact instead of referring to an earlier answer.
- When something breaks: one line on what broke, one line on what it means for the work, then the options. Do not show stack traces unless asked.
- Add new unfamiliar terms to `docs/glossary.md` and mention that addition in one line.

## Keep answers short

- Do not add conversational preambles or a closing recap.
- Lead with the answer. Add detail only when it changes a decision.
- Prefer bullets and compact tables over long paragraphs.
- Default ceiling: 150 words. A status check gets three lines. Go longer only when asked to explain, justify or walk through something in detail.
- Use at most one table with five rows unless the full data was requested.
- Do not reprint a file just written or edited; state its path and what changed.
- Do not reread a file already read in the current session unless it changed.
- Edit files in place. Use full-file writes only for new files or genuine total rewrites.
- Ask a short clarifying question when an unresolved choice would materially change the result.

## This project

- This is a NextLeap Product Management graduation case study on Myntra, a fashion e-commerce platform.
- This is a research programme answering one question: after someone saves a fashion item, what are they still unsure about? The AI discovery engine is one instrument inside it, not the project.
- Read `ROADMAP.md` first. It is the execution order — work the next unticked step and tick it when done.
- Folders: `synthesis/` is the thinking (decomposition, problem choice, solution, metrics, risks); `research/` is the evidence instruments (survey, desk research); `analysis/` is the discovery engine's workings; plus `data/`, `docs/`, `prototype/`, `scripts/`.
- Never blend the three evidence tiers: our counts (always with a denominator), cited research (always with their n), survey answers (always against a named base — 19 qualifying, or 17 savers for the free-text). No table and no sentence mixes two.
- The business metric is user-level — "% of users who buy at least one saved item within 30 days" — never per-item conversion.
- Never move or rename anything under `analysis/`, `data/` or `docs/publish/`: the live published page cites 37 files by exact path and `scripts/sync_publish.py` verifies them.
- Deliverables are Product Management artefacts for a hiring panel and mentor. Writing quality matters as much as correctness.
- Never invent data, numbers, sources or user quotes. Cite real numbers; label illustrative numbers `[assumed]`.
- Flag guesses explicitly rather than presenting them with false confidence.
- Plan multi-step work in three to five bullets and get approval before building.
- Ask before deleting or overwriting anything already reviewed.
- Update `README.md` in the same change whenever a phase completes, a document is added or the Status section becomes inaccurate.

## Data and analysis work

Apply this section when working with Python, notebooks, SQL, CSV or spreadsheet files, or anything under `analysis/` or `data/`.

- State the finding in one plain sentence before explaining the method.
- Give the sample size and date range alongside every reported number.
- Distinguish correlation from causation explicitly.
- Call out nulls, duplicates, outliers and other data-quality caveats instead of silently dropping rows.
- Never overwrite raw data. Write cleaned or derived data to a new file.
- Use the `data-analytics:visualize-data` skill for charts, graphs and dashboards.
- Explain each statistical method in one plain sentence before showing it.

## Prototype work

Apply this section when working with HTML, JSX, TSX, CSS or anything under `prototype/`.

- Prototypes demonstrate a product idea, not production architecture. Favour clarity and speed.
- Keep a prototype self-contained in one file where practical so it opens with a browser double-click.
- Match Myntra's real interface conventions when mimicking screens and label mock or placeholder content clearly.
- Use the `ui-ux-pro-max` skill before designing or building a shareable page.
- After building, state in one line how to open and view it.

## Deck work

- Read `deck/deck-plan.md` before touching either deck — it is the self-contained build spec.
- Max 10 slides, and every title states the slide's key message, not its section name.
- Font 14 is the body-text floor: nothing below 18.67px (= 14pt on a 13.333in × 7.5in page), in a stylesheet or an inline style.
- Never put the fellow's name, or a GitHub link, anywhere in a deck.
- Write for a reader who is not in the research: lead with the plain sentence, move the method to a footnote line — never delete it.
- Take colours only from a `:root` block that clears the palette contract in `deck/palettes.css`; never hardcode a hex outside it.
- Run `python3 deck/check-deck.py` after any deck change, then render to PDF and look at every page — slides clip silently.
- Never invent a number, quote or persona detail; if a figure is not in `deck/deck-plan.md` §8, say so instead of guessing.

## Specialist agent methodology gate

- Project-scoped Codex agents live in `.codex/agents/`; Claude Code agents remain in `.claude/agents/`.
- Codex subagents default to `gpt-5.6-terra` at medium reasoning through `.codex/config.toml`; custom evidence agents pin the same values so a parent-model change cannot alter their behaviour.
- For batch work, spawn one no-history subagent per batch. Pass only the batch path and fixed instruction-file paths; never pass earlier verdicts, summaries or cross-batch observations.
- Stop for human review after every fifth completed batch before dispatching more batches.
- Increase a custom agent to Terra high only after a sealed representative test shows medium is insufficient. Use Sol only after Terra high also fails, then record the decision and rerun every affected batch.
- The Codex `track-a-filter` and `track-b-researcher` agents are available only for inspection, dry runs and workflow quality checks.
- Do not use a Codex agent to create evidence that enters the published analysis while C0 (the approved-model decision) remains locked to Claude Sonnet 5.
- Moving evidence production to Codex requires an approved model bake-off and a complete rerun of every affected batch. Never mix models inside one published run.

## How this rulebook grows

- Add a durable rule only after the same correction happens twice, a decision must persist across sessions or a new collaborator would need the preference.
- Propose the exact one-line rule and wait for yes/no approval before writing it.
- Keep each rule checkable and avoid near-duplicates or contradictions.
- Mirror approved project-wide changes in both `AGENTS.md` and `CLAUDE.md`.
- Mirror approved data-, prototype- or deck-specific changes in this file and the matching file under `.claude/rules/`.
- Put multi-step procedures in an agent or skill, not in this rulebook.
