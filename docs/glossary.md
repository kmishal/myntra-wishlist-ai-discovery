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
| Boundary test | Take the two driver categories most likely to be confused, pull five real examples of each, and try to sort them by the written definition alone. If a person can't, the AI can't either — the definitions get tightened before any classifying starts. |
| Codebook | The frozen list of drivers with definitions, used to classify consistently. Written once, then not changed mid-run. |
| Validation set | A sample labelled by hand *before* seeing the AI's answers, used to measure how often the AI agrees. Labelling afterwards isn't validation. |
| Primary research | Evidence we collected ourselves — our corpus, our interviews. We compute its numbers. |
| Secondary research | Evidence someone else published — studies, industry reports. We cite their numbers, never recompute or merge them with ours. |
| Behavioural segment | Grouping users by what they do (size-unsure, occasion-driven, price-anchored) rather than who they are (age, income) — because text reveals behaviour but not demographics. |
| Severity | A second label on each mention recording *what happened to the purchase* — not how annoyed the person sounded. Three levels: Delayed, Diverted, Dropped. |
| Delayed / Diverted / Dropped | The three severity levels. **Delayed** — still wants it, hasn't bought. **Diverted** — bought it somewhere else. **Dropped** — gave up on the item. They're the only three ways the 30-day business metric can fail, which is what makes the scale defensible rather than invented. |
| `not_stated` | The fourth severity bucket, for a comment that names a blocker but never says what happened next. Expected to be common. Guessing an outcome from an angry tone is the mistake this bucket exists to prevent. |
| Outcome-stated rate | The share of relevant mentions that actually say what happened to the purchase. Measured by hand in Phase 0. Below ~30% and severity gets dropped entirely. |
| Outcome split | The breakdown of a driver's mentions across Delayed / Diverted / Dropped. Reported as three percentages, e.g. *12% / 31% / 57%*. This — not a score — is how drivers are compared on their influence on the business metric. |
| Constraint flag | Whether a driver is something we're allowed to act on given the no-discounts rule: in bounds, partial, or out of bounds. A judgement, labelled as one, kept in its own column rather than folded into any number. |
| Combined score (rejected) | A single number made by multiplying volume by severity by addressability. Deliberately **not** used — it hides a judgement inside something that looks calculated, and would need an invented figure for how many delayed purchases eventually convert. |
| RAG (retrieval-augmented generation) | Searching a document store for relevant passages and pasting them into the prompt before the model answers. Solves one problem: the knowledge base is too big to fit in the prompt. **Not needed here** — our codebook is two pages and fits whole. |
| Ordinal scale | A ranking where the order is meaningful but the gaps aren't equal — Dropped is worse than Delayed, but not "twice as bad". Why severity is reported as a distribution (12% / 31% / 57%) and never as an average. |
| API | A sanctioned door into a site's data, meant for programs rather than people. Preferred over scraping because it's the site's own offer, so using it needs no excuse in the method section. |
| OAuth credentials (client ID / secret) | The username-and-password equivalent for a *program* rather than a person. Reddit issues these per app; without them its API returns "Blocked" and nothing else. |
| Responsible Builder Policy | Reddit's rule, live since Nov 2025, that every new app needs manual approval before its API access works. Typical wait 2–4 weeks, often no reply. This is what closed Reddit's live API to this project. |
| PRAW | A Python library that makes Reddit's API easier to call. Does **not** avoid the approval gate — it asks for the same OAuth credentials on line one. A nicer way through the same locked door. |
| Pushshift archive | A published archive of Reddit posts and comments, 2005 to Dec 2025, released per-subreddit for research use. The standard dataset for academic Reddit work — free, citable, and needs no API access. |
| Apify | A commercial service that scrapes sites which don't grant API access, via its own proxies. Works on Reddit today for ~$0.58/1k comments — and is the one route `architecture.md` §10 rules out. |
| RSS feed | A plain, machine-readable list of a site's recent items. Apple publishes App Store reviews this way — no key needed, but it only reaches back a couple of days. |
| Quota units | How Google meters API use. YouTube gives 10,000 free per day; a comment pull costs 1 unit per 100 comments, a search costs 100. So searching is the expensive part, not collecting. |
| Strict pass (Rule A) | An item that counts because the text shows the hesitation itself, before or instead of buying — *"had it in my cart, still haven't bought it"*. |
| Inclusive pass (Rule B) | An item that counts because the person bought it, it went wrong, and the text reveals the doubt a shopper would carry in beforehand — *"ordered 3 sizes because you can never tell"*. Every strict pass is automatically an inclusive pass, so inclusive is always the bigger bucket. |
| False positive | An item the filter passed that shouldn't have — e.g. a late-delivery complaint marked relevant. Inflates the count while making the findings worse, which is why a higher pass rate is not automatically better. |
| Stratum (screened / random) | A slice of the sample drawn on purpose. **Random** — items picked blind, used to estimate the true rate. **Screened** — items pre-filtered for likely topic words, used to find enough examples to judge. |
| Desk research (Track B) | Answering a question by finding and citing research someone else already published, rather than collecting our own data. Here it is a full answer with a citation attached — not a lesser one — because it is the only thing that answers three of the ten spec questions. |
| Blank context | Starting a fresh AI instance with no memory of previous batches. Stops the model drifting — "the last twenty were all size complaints, this one probably is too" — which is what makes the run reproducible rather than a chain of guesses. |
| Transfer note | A one-line honest statement of how far a cited finding plausibly applies to *our* setting. Most e-commerce research is US or EU; saying "unclear whether this holds for Indian fashion shoppers" is what makes the citation usable instead of misleading. |
| Agent definition file | A small markdown file in `.claude/agents/` that gives a subagent its job, its rules and its model, so the same instructions run identically every time instead of being retyped per batch. |
| Topic screen | A cheap keyword pass, run on your own computer with no AI involved, that keeps only items naming a retailer or the act of shopping online. It answers "is this about our subject at all?" — never "is this about size, or price, or fit?" Screening on blocker words would hand the search list back as a finding. |
| Batch | A ~50-item file handed to one subagent with a blank context. The unit of isolation, not just a convenient file size — it is what stops the model carrying assumptions from one set of items into the next. |
| Survival rate (by source) | The share of a source's items that get through the topic screen. Reddit 1.7%, Google Play 34.6%, Apple 29.3% — so the screened set has a very different mix than the collected corpus, and that shift is a limitation to declare rather than hide. |
| Source mix | The proportion each platform contributes to a set of items. It matters because the mix decides whose voice the final percentages represent. |
| Basis (the `basis` column) | A tag on every comment the filter keeps, recording *why* it counted — a lived episode, a worry about what happens after buying, a pattern across saved items, asking others for reassurance, someone else's story, or general advice. It exists so the final table can be reported narrowly or broadly without re-running anything, and both numbers published. |
| Context (the `context` column) | The parent comment or post title from the same Reddit thread, attached to an item. A reply saying *"I've been eyeing this one"* names its item somewhere else; without the parent the item is unrecoverable. The filter may read it only to work out what "this" refers to — the verdict stays about the comment itself. |
| Quarantined source | A source collected but tagged so it can be removed from any count later. Deal subreddits are the case in point: price is the room's subject there, so those items would inflate price as a driver if mixed in silently. |
