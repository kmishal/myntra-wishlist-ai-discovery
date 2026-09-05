# Risks and rollout for WhatsApp Fit Watch

**ROADMAP Stage 9. Completed 5 September 2026.**

> **The risk that can kill Fit Watch is not the interface.** It is a credible-looking system that
> rarely finds new evidence, links the wrong evidence, or spends messaging trust without improving
> the user-level 30-day purchase outcome.

---

## 1. Product and operating risks

| Risk | What it costs | Mitigation | Signal that it is happening |
|---|---|---|---|
| **New evidence is too sparse** | Most followers never receive value; the alert layer cannot move the business metric at useful scale | Run a 30-day historical replay first; begin with high-review-velocity products; allow a materially changed evidence summary rather than any new review | Low exact-product-size qualifying-event incidence or opportunity concentrated in very few products |
| **Evidence is linked or framed incorrectly** | A false personal claim breaks trust and may cause a poor purchase | Require exact product, variant and considered size; verified purchase; approval; neutral wording; underlying reviews visible | Mismatch audit failures, customer reports, reversals after review moderation or conflicting metadata |
| **WhatsApp becomes a nag** | Opt-outs, blocks and complaints damage a channel used by the wider business | Explicit Follow action; one alert per saved item; conservative user-level cap; stop control; suppress after purchase, removal, expiry or consent withdrawal | Rising opt-outs, blocks, reports, disablement or users reaching the cap |
| **Purchase rises but decision quality falls** | More cancellations, multi-size ordering or fit-related returns can erase value and increase operating cost | Keep returns unchanged; show disagreement; avoid guaranteed-fit language; read mature purchase-quality outcomes before scaling | Treatment-control deterioration in cancellations, multi-size orders, returns or fit-related return reasons |
| **The deep link or product state is stale** | The shopper returns but meets the wrong review, wrong size or an unavailable item | Revalidate product and size at open; land on the exact evidence; keep the wishlist as the persistent source of truth | Deep-link failures, size reset, unavailable variant at open or repeated back-navigation |

No threshold is invented here. The audit and control group establish the baselines against which a
material deterioration is judged.

---

## 2. Research risks we disclose

These weaknesses affect confidence in the problem choice, not the functioning of the prototype.

- **19 qualifying volunteers from a personal network; 17 supplied the free-text saver story.** The
  sample is self-selected and no percentage is computed from it.
- **No interviews.** The form replaced them, so it cannot probe why an answer changed or separate
  all four rival explanations.
- **The engine's segment field is its weakest output.** About half the 191 fashion mentions carry
  no segment, and two models agreed on the field only 60% of the time.
- **The topic screen changed the source mix.** It retained proportionally less Reddit than app-store
  text, so the final evidence does not represent the collected corpus evenly.
- **Talk is not behaviour.** Neither public comments nor the survey show what a Myntra shopper
  actually clicked or bought.

**Mitigation:** treat fit and appearance as the hypothesis being tested, define *savers who verify*
from behaviour that exists before treatment, keep the broad eligible population in the experiment,
and let the purchase outcome contradict the research.

---

## 3. Rollout with stop conditions

| Stage | Goal | Proceed when | Stop or revise when |
|---|---|---|---|
| **0 · Audit** | Measure evidence coverage, new-review incidence, size capture and reachable consented users | Enough exact-product-size opportunities exist to power a useful test | Opportunity is too sparse or matching cannot be audited reliably |
| **1 · Evidence** | Test the size-specific Evidence Drawer against today's save experience | The user-level 30-day outcome or mechanism evidence supports continued testing without guardrail harm | Users see more evidence but purchase behaviour does not change, or evidence quality fails |
| **2 · Reactivation** | Add voluntary Follow and one Fit Watch alert in high-review-velocity categories | The alert adds purchase value beyond the evidence layer and trust signals remain healthy | Opens rise without purchase, consent failures occur or messaging trust worsens |
| **3 · Scale** | Expand only the product-size pairs and channels that passed | Effects persist across later entry cohorts and operations remain reliable | Benefit concentrates too narrowly, purchase quality worsens or merchant fairness becomes unacceptable |

Size Memory is the planned alternative if Stage 0 shows that new-review arrival is structurally too
sparse. Price and scarcity remain separate hypotheses and do not enter the fit experiment.

---

## 4. Sources

- `synthesis/solution-options.md` — options, choice, constraints and evidence-coverage gap
- `synthesis/success-metrics.md` — decision metric, diagnostics, guardrails and experiment order
- `prototype/fit-watch/architecture.md` — real-versus-mocked boundary and deployed journey
- `prototype/fit-watch/edgecases.md` — qualification, suppression, consent and failure conditions
- `research/survey/findings.md` — primary-research bases and method limitations
- `analysis/segment-analysis.md` — segment coverage and agreement limitation
- `docs/architecture.md` — topic-screen and source-mix limitation
- User-supplied `Fit_Solutions_RICE_Deck_Content.md`, 5 September 2026 — rollout and risk framing
