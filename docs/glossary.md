# Glossary

Plain-English definitions of terms used in this project. Grows as new terms come up — ask to add one if something here isn't clear.

| Term | What it actually means |
| --- | --- |
| CLAUDE.md | The rulebook file Claude reads automatically at the start of every session — how to talk, what the project is, what's allowed. |
| Context window | The total amount of text (instructions + conversation + files) Claude can "see" at once in a session. Like short-term memory with a size limit. |
| Token | A chunk of text (roughly a word or part of a word). Claude reads and writes in tokens, and usage limits are measured in them. |
| Output tokens | The words Claude writes back to you. These are the most expensive part of a response — the reason answers should stay short. |
| Prompt caching | Anthropic reusing parts of a previous request (like this rulebook) instead of reprocessing it from scratch, which saves cost and time. |
| Compaction (`/compact`) | Squashing a long conversation into a short summary so the session can keep going without hitting the size limit. |
| Path-scoped rule | A rule file that only loads when Claude opens a matching file type (e.g. a data-analysis rule that only loads for `.csv` files) — saves tokens when it's not relevant. |
| Skill | A packaged set of instructions for a specific kind of task (e.g. making a chart) that Claude loads only when needed. |
| Subagent | A separate Claude instance spun up to do one focused task, then report back — used to keep the main conversation shorter. |
| Repository (repo) | A project folder tracked by version control (Git), so changes over time can be saved and reviewed. This project isn't one yet. |
| Plan mode | A mode where Claude proposes an approach and gets approval before making any changes. |

## Research & analysis terms

| Term | What it actually means |
| --- | --- |
| Corpus | The full body of text collected for analysis — every Reddit comment, review and post we gather, treated as one dataset. |
| API | A sanctioned way to request lots of data from a service at once (Reddit, YouTube), instead of copying pages by hand. Comes with rules about how much you can take. |
| Claude Code vs. Claude API | Claude Code is this chat — one long conversation, good for judgment work. The Claude API is a script that asks Claude the same question about each item separately. **This project uses Claude Code**, with `/clear` between batches to get the same fresh-start effect. |
| Context drift | When a long conversation quietly changes how Claude judges things — decisions made early linger and colour later ones. The reason we `/clear` between batches. |
| Batch | A chunk of ~50 mentions classified in one go, between two `/clear` resets. |
| Self-consistency (test-retest) | Classifying the same items twice at different points in a run, then checking whether the answers match. Measures whether drift happened, instead of just hoping it didn't. |
| Checkpoint | A deliberate stop every 5 batches where you review the output before the run continues. Caps the cost of a systematic mistake at 5 batches instead of 30. |
| Stratified sample | A sample drawn proportionally across every source and the whole date range, rather than just taking the first N rows. Stops one source's quirks from shaping the whole codebook. |
| Scraping | Automatically reading data off web pages that don't offer an API. Often against a site's terms of service — we prefer APIs. |
| Deduplication | Removing repeated items so the same comment isn't counted twice and inflating a number. |
| Unit of analysis | The thing being counted. Here it's a *mention*, not a post — because one post can contain three separate complaints. |
| Mention | One distinct blocker expressed in one piece of text. "It's pricey and I don't know my size" = two mentions. |
| Relevance filter | The step that decides whether a collected item is actually about post-desire hesitation. Sets the denominator for everything downstream. |
| Denominator | The "out of what" in a percentage. "30% of relevant mentions (n=240)" — 240 is the denominator. Without it a percentage means nothing. |
| Open coding (inductive coding) | Reading a sample with no pre-set categories and letting the categories emerge from what's there — rather than deciding the answers first and sorting text into them. |
| Codebook | The frozen list of drivers with definitions, used to classify consistently. Written once, then not changed mid-run. |
| Validation set | A sample labelled by hand *before* seeing the AI's answers, used to measure how often the AI agrees. Labelling afterwards isn't validation. |
| Primary research | Evidence we collected ourselves — our corpus, our interviews. We compute its numbers. |
| Secondary research | Evidence someone else published — studies, industry reports. We cite their numbers, never recompute or merge them with ours. |
| Behavioural segment | Grouping users by what they do (size-unsure, occasion-driven, price-anchored) rather than who they are (age, income) — because text reveals behaviour but not demographics. |
