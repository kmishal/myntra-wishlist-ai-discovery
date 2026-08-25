# Same Rules, Same Rows, Different Judgment

*What a 100-row Sonnet 5 vs. Terra-medium test taught me about choosing LLMs for structured research*

Two language models returned the same headline result: **nine strict positives out of 100 rows**.

That sounds like a match. It was not.

One model missed a row the other accepted. It then accepted a different row the other rejected. At the aggregate level, those errors cancelled each other out. If I had compared only totals, I could have switched models, continued the research and never noticed that different evidence had entered the denominator.

That was the most useful result of a small workflow-portability test I ran while moving a structured research pipeline between two agent environments. The established workflow used Claude Sonnet 5. The candidate workflow used `gpt-5.6-terra` at medium reasoning. Both applied the same written relevance rule to the same 100 rows, in fresh subagent contexts.

The final agreement figures were high:

- **98%** on the strict verdict.
- **97%** on the inclusive verdict.
- **92%** on the reason category, or `basis`.

But reading every disagreement showed that the remaining errors were not random formatting noise. They sat exactly on the boundaries that mattered: who expressed the doubt, whether a specific desired item existed, and whether the text described advice or active seeking.

My conclusion was deliberately narrow: **Sonnet remained the safer model for this workflow.** That does not make it universally better. It means I did not have enough evidence to replace it in a live research method.

## The model was setting the denominator

The task was part of a fashion-commerce research project. I had thousands of public comments, but only a small share described the behaviour I actually wanted to study: a person wanted a specific product and something interfered before they bought it.

A complaint about a delayed delivery did not count. Neither did a generic rant about an app or a one-off bad purchase. A relevant item needed three elements:

1. A specific product, or an explicit group of saved or carted products.
2. Evidence that somebody wanted it.
3. Evidence that something caused hesitation, delay, diversion or abandonment.

Each row received two verdicts. The **strict** rule counted hesitation before or instead of purchase. The **inclusive** rule also admitted post-purchase evidence when it clearly revealed uncertainty a buyer would have carried into the decision.

Every accepted row also received a basis such as `episode`, `seeking`, `pattern` or `advice`. That label mattered because it separated first-hand experiences from questions, repeated behaviour and guidance given to somebody else.

This was not ordinary text tagging. The filter determined which rows entered the evidence base. Every percentage later in the project used that filtered set as its denominator. A false positive silently weakened every later claim; a false negative removed real evidence.

I had already selected Sonnet through an earlier bake-off and locked it for the active research run. The purpose of this new test was not to overturn that decision casually. It was to ask whether the workflow could move into Codex without changing its behaviour.

## Fresh context was part of the method

Long conversations accumulate history. If one model classifies hundreds of comments in a single thread, earlier decisions can influence later ones: a run full of size complaints can make the next ambiguous comment look like another size complaint.

I treated each 50-row batch as an isolated unit. One fresh subagent received a fixed instruction file and one named batch. It did not receive earlier batches, earlier classifications or a summary of what the project had already found. A new worker handled the next batch.

That isolation was meant to keep the rule applied to row 900 close to the rule applied to row 40.

For the Codex version, I pinned the custom worker to `gpt-5.6-terra` with medium reasoning rather than allowing it to inherit whatever model the parent conversation happened to use. [Official OpenAI documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents) supports setting the model and reasoning effort per custom agent and describes medium as a balanced default. The [OpenAI model guide](https://learn.chatgpt.com/docs/models) lists Terra as a balanced GPT-5.6 model for everyday work.

The comparison still was not a pure laboratory benchmark. The Claude and Codex agent wrappers were functionally aligned, but they were not byte-for-byte identical. Each platform also supplied its own system and project instructions. The defensible claim is **same rule, same rows and comparable fresh-context workflows**—not “identical prompt, only the weights changed.”

## I chose two different failure conditions

I did not draw 100 random rows. I selected two existing 50-row batches after inspecting the Sonnet results:

- A **positive-rich batch**, where Sonnet had accepted nine rows under both rules. This tested whether Terra could find the relevant signal.
- A **zero-positive batch**, where Sonnet had rejected every row. This tested whether Terra could resist plausible-looking complaints and recommendations.

That choice makes the sample useful as a challenge set, but not representative of the full corpus. The resulting percentages describe agreement on these 100 selected rows, not expected accuracy on all future data.

Each Terra worker saw the written relevance rule and its named batch. It did not see Sonnet's output. Both result files had to preserve the same five-column contract, row order, identifiers and 15-word reason limit.

The mechanical side passed cleanly: no missing rows, reordered identifiers, invalid labels or output-contract violations. The interesting differences were all judgment calls.

## Equal totals concealed different evidence

The positive-rich batch produced the expected recall pressure. Sonnet returned nine strict and nine inclusive positives; Terra returned eight and eight. They agreed on 49 of 50 strict verdicts and 49 of 50 inclusive verdicts.

The zero-positive batch produced the opposite pressure. Sonnet returned zero positives. Terra returned one strict positive and two inclusive positives.

| Test condition | Sonnet strict / inclusive | Terra strict / inclusive | Strict agreement | Inclusive agreement | Basis agreement |
|---|---:|---:|---:|---:|---:|
| Positive-rich batch | 9 / 9 | 8 / 8 | 98% | 98% | 88% |
| Zero-positive batch | 0 / 0 | 1 / 2 | 98% | 96% | 96% |
| **Combined** | **9 / 9** | **9 / 10** | **98%** | **97%** | **92%** |

Across both batches, three rows differed on at least one verdict. Five more kept the same yes/no result but changed the basis. That produced eight rows requiring manual review.

The strict totals illustrate why aggregate validation is dangerous. Both models reported nine positives. Yet relative to the Sonnet reference, Terra had one missed positive and one added positive. The count looked stable while the membership changed.

For a research denominator, membership is the result.

## The disagreements exposed four boundary problems

I read the item text, permitted context, written rule and both outputs for all eight disagreements. Because I did this after seeing both answers, it was qualitative adjudication rather than blinded accuracy measurement. Six cases favoured Sonnet; two remained genuinely debatable.

### 1. A reply is not its parent

Several forum rows contained a short reply plus a parent comment for context. The rule allowed the parent only to resolve what words such as “it” referred to. The verdict still had to come from the reply itself.

In three basis disagreements, the reply was giving a product or retailer recommendation while the parent was asking for reassurance. Sonnet labelled the reply as `advice`. Terra labelled it as `seeking`.

The yes/no verdict stayed the same, but the evidence attribution changed. If basis labels are later used to compare first-hand behaviour with advice or questions, this is not cosmetic.

### 2. General distrust is not a specific product decision

One app-store review described years of declining garment quality and a decision to stop using the platform. Terra admitted it under the inclusive rule as a repeated pattern. Sonnet rejected it.

The review contained strong dissatisfaction, but it did not identify a specific desired product or a saved-product group. Under the written rule, Sonnet's narrower answer was more consistent. Terra had recognised a real consumer problem, but not the one this research question was measuring.

This distinction is where generic sentiment analysis often fails: relevance depends on the decision being studied, not the intensity of the complaint.

### 3. Important evidence can hide inside long text

Terra rejected a long product review as lacking hesitation. Buried inside it, however, the writer described holding off on one product type for a long time and repeatedly watching another product before finally buying.

Sonnet found that pre-purchase behaviour and classified the row as a first-hand episode. This was the clearest Terra miss. It also mattered because long, messy consumer posts are normal input for the workflow, not an edge format that can simply be removed.

### 4. Correct verdicts can still carry unstable meaning

Other rows agreed on relevance but changed `seeking` to `episode`, or `pattern` to `episode`. One of these was genuinely ambiguous: a first-person review described several cancellations, making both a lived episode and a repeated pattern plausible.

That ambiguity is useful feedback. Sometimes disagreement identifies a weaker model. Sometimes it identifies a rule boundary that a human should clarify before scaling the workflow.

## Sonnet did not have more batch history

The observed advantage was not that Sonnet knew more about the project. Both workflows were designed to start each batch fresh. Neither worker was supposed to carry earlier classifications into the next batch, and Terra did not receive the Sonnet outputs before finishing.

What differed was how the models applied the available evidence. In this sample, Sonnet was more consistent about separating a reply from its parent, enforcing the specific-product requirement and finding a relevant sentence inside long text.

That is an observation about outputs. The test cannot reveal the internal architectural reason, compare training data or prove that Sonnet has a generally superior context window. [Anthropic's official model overview](https://platform.claude.com/docs/en/about-claude/models/overview) verifies the Sonnet 5 model name; it does not explain these row-level outcomes.

## The decision was not to switch

A 98% agreement figure initially looks strong enough to proceed. But the practical question was not “Are these models usually similar?” It was “Can I change the model halfway through an evidence-producing run and still defend one consistent method?”

For that decision, the answer was no.

I kept Sonnet as the evidence-producing model. Terra remained useful for workflow inspection, dry runs and quality assurance, but its classifications did not enter the active research denominator. If I reopen the decision, I will use a larger sealed set with independent human labels and rerun every affected batch under whichever model wins.

The point is not loyalty to one vendor. It is method integrity. Changing models midway through a run is like changing a codebook midway through a survey: even if the totals look similar, the underlying measurement has changed.

## A reusable way to test models for real work

This small experiment changed how I think about model selection. I would reuse six steps:

1. **Freeze the rule before testing.** Otherwise the evaluation moves whenever an answer feels inconvenient.
2. **Test both recall and restraint.** Include cases rich in true signal and cases full of tempting near-misses.
3. **Isolate each batch.** Do not let prior model answers become hidden examples for the next decision.
4. **Compare rows, not just totals.** Equal counts can conceal offsetting false positives and false negatives.
5. **Read every disagreement.** Agreement measures imitation of a reference; adjudication reveals whether the reference itself is convincing.
6. **Do not mix models inside one published run.** Evaluate first, choose once, and rerun the affected work if the model changes.

The broader lesson is simple: model selection should happen at the level of the job. Benchmarks and vendor descriptions can narrow the shortlist. Only a sealed test built around your actual rules, data and failure costs can tell you whether a model is safe to use.

In my test, the headline counts said the models matched. The rows said they did not. The rows won.
