# LinkedIn adaptation — Same Rules, Same Rows, Different Judgment

Two LLMs gave me the same headline answer: **9 strict positives out of 100 rows**.

They still disagreed on which rows counted.

I was testing whether a structured research workflow could move from Claude Sonnet 5 to `gpt-5.6-terra` at medium reasoning without changing the evidence it produced.

Both models received the same written relevance rule and the same 100 rows. Each 50-row batch ran through a fresh subagent with no previous classifications. Terra did not see Sonnet's answers before finishing.

The results looked strong:

- 98% strict-verdict agreement
- 97% inclusive-verdict agreement
- 92% basis agreement

But eight rows needed manual review.

Terra missed one positive hidden inside a long product review. It also admitted a general platform-trust complaint that lacked the specific desired product required by the rule. In several forum replies, it assigned the parent comment's seeking behaviour to the reply itself, changing `advice` into `seeking`.

The biggest warning was in the aggregate: Terra's one strict false negative and one strict false positive cancelled each other out. Both models still reported nine positives.

Three lessons I am taking forward:

1. **Compare membership, not only counts.** Equal totals can contain different evidence.
2. **Test recall and restraint separately.** Use a positive-rich batch and a zero-positive challenge batch.
3. **Read every disagreement.** Agreement alone measures similarity to a reference, not whether either answer follows the rule.

I kept Sonnet for the active evidence-producing run. That is not a universal ranking of the models; it is a workflow-specific decision based on the errors that mattered here.

Full case study: **[link]**

