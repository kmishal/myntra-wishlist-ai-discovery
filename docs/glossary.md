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
| MCP (Model Context Protocol) | The plug-in standard that lets Claude talk to an outside tool — here, a Google Sheet. The tool offers a short menu of things it can do (list the tabs, read a range), and Claude can only ever do what's on that menu. |
| Hosted MCP server | An MCP tool that runs on someone else's servers rather than your Mac. We tried Google's own for Sheets (`sheetsmcp.googleapis.com`) and abandoned it — it's in Developer Preview and refuses personal accounts. We read sheets with a service account instead; see `docs/sheets-setup.md`. |
| OAuth client | A registered app that can ask a human "may I read your Google data?" and show them a consent screen. Ours is registered in a Google Cloud project you own, and it acts as *you* — so it can reach any sheet your account can. |
| Client secret | The password half of an OAuth client. Our Sheets setup doesn't use one — it signs in with PKCE instead — but if you ever create a client that has one, it lives in the JSON Google gave you and never in this repo. |
| PKCE | A way of proving a sign-in request and the hand-back afterwards came from the same place, using a fresh random code each attempt rather than a stored password. It lets an app sign a human in without storing a secret. Not used by our current sheet setup, which authenticates as a robot rather than as you. |
| Scope | One named permission an app asks for, written as a URL — e.g. `…/auth/spreadsheets.readonly` means "read your sheets, don't change them". An app gets exactly the scopes listed on its consent screen and nothing more. |
| Audience (Internal / External) | Who is allowed to sign in to your OAuth app. **Internal** = only accounts in the Cloud project's Workspace domain, which locks out personal gmail addresses and produces `org_internal`. **External** = anyone you list as a test user. |
| Test user | An account explicitly allowed to grant an unverified app access to its data, capped at 100. Owning the Cloud project does **not** enrol you — administering an app and consenting to it are separate lists, and only the second is checked at sign-in. |
| Redirect URI | The address Google hands you back to after you click "allow". It has to be registered in advance and match exactly, which is why Claude Code needs `http://localhost:45789/callback` added alongside the claude.ai one. |
| Consent screen | The Google page listing what an app is asking permission to do. While it's in "testing" mode only accounts you list as test users can get through — enough for your own sheets, no verification needed. |
| Service account | A robot Google account with its own email address and no human behind it. You share a sheet with it exactly as you'd share with a colleague, and a script signs in as the robot. The point is that it sees *only* what's been shared with it — so a leaked key exposes that sheet and nothing else, unlike signing in as yourself. |
| JSON key | The password half of a service account, delivered as a downloaded file. Anything that can read the file can act as the robot, which is why ours lives at `~/.config/myntra/sheets-key.json`, outside the repo, and why `.gitignore` blocks `*-key.json` as a backstop. |
| Developer Preview (Google) | An approval-gated early-access stage for an API. The catch that cost us an afternoon: the Cloud console lets you switch a preview API to "Enabled" without being approved, so the setup looks finished while every call is still refused with a permission error. |
| Google Sheets API | The long-standing, generally-available way to read and write sheets from code. Distinct from the *Sheets MCP API*, which is a newer preview-gated wrapper — the plain one works on any account and is what `scripts/fetch_sheet.py` calls. |
| User-level metric | A metric whose denominator is *people*, not things. "% of users who bought at least one saved item" — a person with 40 saves and 1 purchase counts as a full success. The brief's goal is written this way, which is why `synthesis/metric-decomposition.md` is built this way. |
| Item-level metric | A metric whose denominator is *saved items*. The same person with 40 saves and 1 purchase scores 2.5%. It answers a different question, and rewards different work — improving the average item rather than clearing one item per person. |
| Conditional rate | A percentage measured only on whoever survived the previous step. "Of the users who came back, the share who found something still in stock." Terms defined this way can be multiplied together; percentages of the whole population cannot. |
| Item-scoped vs account-scoped blocker | Whether a blocker hits one saved item or the whole wishlist at once. Sizing doubt is item-scoped — pick a familiar brand instead. Distrust of the returns policy is account-scoped — it applies to all forty items simultaneously, so there is nothing to switch to. |
| Hard gate | A step in a funnel that nothing downstream can compensate for. If the item is out of stock in your size, no amount of reassurance about fit or returns can rescue that purchase. |
| RICE | A way of ranking work by scoring four things and combining them: **R**each (how many people it affects), **I**mpact (how much it matters to each one, on a fixed 3 / 2 / 1 / 0.5 / 0.25 scale), **C**onfidence (how sure you are, 100% / 80% / 50%) and **E**ffort (person-months). Score = Reach × Impact × Confidence ÷ Effort. All four are openly estimates — that is the model's design, not a flaw in it. This project did **not** choose its problem this way; RICE was run afterwards as a cross-check, in `synthesis/problem-selection.md` §7A. |
| Cross-check (as used here) | Re-running a decision through a different method to see whether the answer holds. It is not a second decision: if the two disagree, the original stands and the disagreement is written down rather than quietly resolved. |
| JTBD (jobs to be done) | A way of stating what someone is trying to get done, in their own terms, so the solution isn't smuggled into the wording of the problem. "I want to see it worn by someone my size" is a job; "show buyer photos" is one way of doing that job, and there are others. The project's job statement is in `synthesis/solution-options.md` §1. |
