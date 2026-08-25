# Assignment Brief — Wishlist → Purchase Conversion

<meta>
  <deliverable_count>3</deliverable_count>
  <parts>7</parts>
  <source>Fellowship assignment, original wording preserved; structure and labelling added.</source>
</meta>

---

## 1. Setup

<role>
Product Manager, Growth Team.
</role>

<product_choice required="true" pick="exactly one">
- Myntra
- AJIO
- Nykaa Fashion
</product_choice>

<context>
Millions of users browse fashion products, save items they like, and add products to their wishlists.

A wishlist is a distinctive signal: the user has expressed explicit interest in an item but has stopped short of purchasing it.

Over time users accumulate dozens or hundreds of wishlisted products, while only a small proportion eventually convert to purchase.
</context>

<business_goal>
Increase the percentage of users who purchase at least one item from their wishlist within 30 days of adding it.
</business_goal>

<why_it_matters>
Improving wishlist-to-purchase conversion could:
- increase purchase frequency
- improve monetisation from existing users
- extract greater value from high-intent demand already present on the platform
</why_it_matters>

<hard_constraints>
1. The underlying user problem is NOT given. It must be discovered.
2. The solution CANNOT offer monetary incentives to users.
</hard_constraints>

---

## 2. Parts

### Part 1 — Build an AI-Powered Discovery Engine

<requirement>
Before proposing any solution, build an AI-powered system that analyses user feedback at scale.
</requirement>

<permitted_tools note="any AI-native stack is acceptable">
Claude · GPTs · Agents · Workflows · n8n · Zapier · Perplexity · any AI-native stack of your choice
</permitted_tools>

<sources_to_analyse>
- App Store reviews
- Play Store reviews
- Reddit discussions
- Fashion and shopping communities
- Social media conversations
- YouTube comments
- Product reviews and Q&A where relevant
- Other publicly available conversations about online fashion shopping
</sources_to_analyse>

<questions_the_engine_must_help_answer>
1. Why do users add fashion products to their wishlist?
2. What prevents wishlisted products from eventually being purchased?
3. What uncertainties remain after users have identified a product they like?
4. What causes users to postpone a purchase?
5. How do users compare multiple shortlisted products?
6. What information do users seek outside the platform before purchasing?
7. What role do fit, size, styling, price, reviews, occasion and social validation play?
8. When is the wishlist genuine purchase intent versus simply a bookmarking mechanism?
9. How do these behaviours differ across user segments?
10. What unmet needs emerge consistently across user conversations?
</questions_the_engine_must_help_answer>

<explicit_bar>
The workflow must go BEYOND summarising reviews or performing sentiment analysis.

It must enable you to:
- identify potential opportunity areas
- quantify them where possible
- compare them against each other
in terms of their influence on the stated business metric.
</explicit_bar>

---

### Part 2 — Break Down the Business Metric

<task>
Decompose: **Wishlist → Purchase Conversion** into the relevant product outcomes and user behaviours that could influence it.
</task>

<guidance>
- Think carefully about what needs to change for the business metric to improve.
- Use the decomposition ALONGSIDE the discovery engine output to determine where the highest-potential opportunities lie.
</guidance>

---

### Part 3 — Validate the Opportunity Through User Research

<premise>
AI-generated insights are only a starting point.
</premise>

<task>
1. Choose a target user segment and opportunity area based on the initial analysis.
2. Conduct 5–6 user interviews with respondents belonging to that segment.
</task>

<interview_objectives>
- Why they saved each item
- Whether they still intend to purchase it
- What is stopping them
- What would make them purchase it
- What information they still need
- Whether they are considering alternatives
- What happens outside the app before they decide
- How they currently overcome uncertainty
</interview_objectives>

---

### Part 4 — Define the Problem

<articulate based_on="discovery + primary research">
- The target user segment
- The product outcome you intend to influence
- The root cause preventing the desired behaviour
- Existing user workarounds
- Why solving the problem creates meaningful user value
- Why solving the problem makes business sense
</articulate>

<show_evolution_of_thinking>
Business Metric → Product Outcomes → AI Discovery → Primary Research → Problem Definition
</show_evolution_of_thinking>

<worked_example>
Research might reveal that wishlist conversion is constrained by confidence about fit for one segment and price uncertainty for another. Your research should determine which problem you pursue.
</worked_example>

---

### Part 5 — Build an MVP

<task>
Design and build a functional MVP addressing the identified problem.
</task>

<acceptable_forms>
- A feature within the chosen platform
- An AI-powered workflow
- An AI agent
- A standalone experience connected to the shopping journey
</acceptable_forms>

<deployment_requirement>
The MVP must be deployed to production so that it can be interacted with and tested.
</deployment_requirement>

---

### Part 6 — Define Success

<task order="start with the business metric, then work down">
Define the metrics your solution would influence:
- Leading indicators
- Guardrail metrics
- **The definition of each metric**
- **Your rationale for choosing each**
</task>

<note>
The definitions and rationale are called out as more important than the metric list itself.
</note>

---

### Part 7 — Risks & Mitigation

<task>
- Think about why your solution might fail.
- Identify the most important risks specific to your solution.
- Propose mitigation plans for each.
</task>

---

## 3. Deliverables

<deliverable id="1" type="link">
**AI Discovery Engine**
- A link where the workflow can be tested
- One slide within the final deck explaining how it works
</deliverable>

<deliverable id="2" type="pdf">
**10-slide deck**, covering:
1. Business metric decomposition
2. Discovery engine findings
3. Primary research
4. Problem definition
5. Solution rationale
6. MVP
7. Success metrics
8. Risks and mitigation
</deliverable>

<deliverable id="3" type="link">
**Deployed MVP**
- A publicly accessible prototype, workflow, or agent that can be tested
</deliverable>

---

## 4. Deck Guidelines (strict)

<rules>
1. The Fellow's name must NOT appear anywhere in the slide deck.
2. Maximum 10 slides.
3. Font size 14 — **strictly** adhered to.
4. Slide titles must state the KEY MESSAGE of the slide, not the section name.
   - Bad: "Problem"
   - Good: a succinct statement of the problem itself
5. If using a background colour, ensure text remains readable.
6. Choose colours with colour-blind readers in mind.
7. Link supporting artefacts (e.g. survey URLs) via hyperlink, and ensure the reader has access to those documents.
</rules>

---

## 5. Compliance Checklist

<checklist>
- [ ] One product chosen (Myntra / AJIO / Nykaa Fashion)
- [ ] Discovery engine quantifies and compares opportunity areas (not just summarises)
- [ ] Discovery engine reachable via a testable link
- [ ] Metric decomposition completed
- [ ] 5–6 interviews conducted within one chosen segment
- [ ] Problem definition covers all six required elements
- [ ] Evolution-of-thinking chain shown across all five stages
- [ ] MVP deployed and publicly interactable
- [ ] Success metrics include definitions AND rationale
- [ ] Risks paired with mitigations
- [ ] No monetary incentives anywhere in the solution
- [ ] Deck: ≤10 slides, font 14, no name, message-style titles, colour-blind-safe
- [ ] All hyperlinks open for a reader who is not logged in as you
</checklist>
