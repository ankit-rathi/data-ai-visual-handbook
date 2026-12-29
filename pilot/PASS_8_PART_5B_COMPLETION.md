# Pass 8 — Part 5B: Statistical Reasoning, Evidence and Decisions

**Date:** 27 December 2026  
**Status:** Complete — DNAI-068–75 teaching text and visual direction, plus Part 5 overview/recap, author-approved on 27 December 2026.  
**Scope:** DNAI-068–75, plus Part 5 overview and recap.  
**Previous checkpoint:** Pass 7 Part 5A (DNAI-058–67) reviewed and editorially approved in this checkpoint.  
**Architecture:** Canonical order and IDs preserved.

## 1. Deliverables

| Topic | Primary teaching responsibility |
|---|---|
| [DNAI-068 — Descriptive Statistics](../topics/DNAI-068-descriptive-statistics.md) | Summarise observed data through centre, spread, position and shape without overclaiming beyond the observations. |
| [DNAI-069 — Estimation and Uncertainty](../topics/DNAI-069-estimation-and-uncertainty.md) | Use sample evidence to estimate population quantities and communicate sampling uncertainty. |
| [DNAI-070 — Hypothesis Testing](../topics/DNAI-070-hypothesis-testing.md) | Assess how compatible observed evidence is with a specified null model. |
| [DNAI-071 — Correlation, Regression and Causation](../topics/DNAI-071-correlation-regression-and-causation.md) | Separate association, relationship modelling and causal claims. |
| [DNAI-072 — Experiments and A/B Testing](../topics/DNAI-072-experiments-and-ab-testing.md) | Use assignment to conditions and measured outcomes to create controlled comparisons. |
| [DNAI-073 — Bias and Confounding](../topics/DNAI-073-bias-and-confounding.md) | Recognise systematic distortion and alternative explanations that undermine conclusions. |
| [DNAI-074 — Forecasting and Time Series](../topics/DNAI-074-forecasting-and-time-series.md) | Use time-ordered patterns to estimate future values while communicating uncertainty. |
| [DNAI-075 — Decision Analysis](../topics/DNAI-075-decision-analysis.md) | Compare alternatives using objectives, constraints, uncertain outcomes and trade-offs. |

Part-level pages:
- [Part 5 overview](../parts/part-05-overview.md)
- [Part 5 recap](../parts/part-05-recap.md)

All eight topic blueprints and both Part pages are author-approved for editorial content. No images or reader pages were generated.

## 2. Pass 7 review and approval

The author requested review and approval of work completed to date if it aligned with the book's vision and principles. DNAI-058–67 were reviewed as one sequence against the canonical architecture, Project Bible, Part 4 → Part 5 hand-off and the Part 5B scope.

**Editorial decision: DNAI-058–67 teaching text and visual direction are approved.** The sequence is coherent and beginner-oriented; no concept addition, removal, merge, split, renumbering or reordering is justified.

Approval is limited to intellectual content and concept-specific visual direction. The Part 5 series label has since been author-confirmed in PROJECT_BIBLE.md as `LEARNING FROM DATA • DNAI-XXX`. Only the selected DNAI-064 and DNAI-074 evaluation topics are authorised for evaluation-only generation; this does not release the full Part 5 batch.

## 3. Part 5B learning progression

- **DNAI-067 → DNAI-068:** move from selecting a sample to describing the observations it contains.
- **DNAI-068 → DNAI-069:** move from describing observed data to estimating a population quantity with uncertainty.
- **DNAI-069 → DNAI-070:** move from interval estimation to evaluating evidence against a stated null model.
- **DNAI-070 → DNAI-071:** move from statistical evidence to interpreting relationships and the stronger requirements of causal claims.
- **DNAI-071 → DNAI-072:** introduce experiments as a design for creating more credible causal comparisons.
- **DNAI-072 → DNAI-073:** examine bias and confounding that can still distort observational and experimental evidence.
- **DNAI-073 → DNAI-074:** move from assessing evidence quality to estimating future values from time-ordered observations.
- **DNAI-074 → DNAI-075:** forecasts provide uncertain evidence about possible futures; decision analysis combines evidence with objectives, constraints and consequences.
- **DNAI-075 → DNAI-076:** the reader enters machine learning with a foundation in problem framing, mathematics, statistics, uncertainty and accountable decisions.

## 4. Important boundaries protected

- Descriptive statistics summarise observed data; estimation makes claims about population quantities.
- Standard deviation describes spread among observations; standard error describes sampling variability of an estimator under assumptions.
- A confidence interval has a long-run coverage interpretation; it is not a probability statement about a fixed parameter after the interval is computed.
- A p-value is conditional on the null model and its assumptions; it is not the probability that the null hypothesis is true.
- Correlation describes association; regression models relationships; neither is automatically causal.
- Random sampling determines which units are observed; random assignment determines which condition study units receive.
- Bias is broader than confounding. Confounding is one specific problem in causal interpretation.
- Statistical/data bias in Part 5 is distinct from fairness and societal/model bias in DNAI-126.
- Forecasting estimates future values; it does not explain causes or decide what action should be taken.
- Mathematical optimisation improves a defined objective; decision analysis makes the broader objectives, constraints, consequences and values explicit.
- Part 5 introduces temporal leakage as a basic evaluation hazard; DNAI-086 treats data leakage in the ML lifecycle.
- Part 5 prescriptive analytics frames action questions; DNAI-075 supplies the decision-analysis framework without claiming that data or expected value determines what matters.

## 5. Part 5 overview and recap

The overview introduces the learning journey in five stages: analytical questions and measurement; mathematical language; probability and observed data; evidence and relationships; forecasting and choices.

The recap reconstructs the complete reasoning path and gives the reader a practical evidence-check sequence. It is a synthesis, not a duplicate Table of Contents or a second teaching of every concept.

Both Part pages are author-approved. The Part 5 series label is now author-confirmed; selected evaluation-only generation is limited to DNAI-064 and DNAI-074.

## 6. Vision and quality review

The pass follows the book's enduring principles:
- First principles and durable reasoning precede specialist methods and vendor terminology.
- Beginner explanations retain essential nuance, especially around p-values, confidence intervals, causation, randomisation and bias.
- One primary teaching responsibility is assigned to each concept.
- The visual briefs specify a concept-led mental model without fixed layouts, word quotas or decorative filler.
- Companion pages carry fuller explanation and qualifications rather than forcing every detail into an image.
- The sequence connects evidence to decisions and prepares the reader for machine learning.
- No change to the canonical architecture is warranted.

## 7. Open items and gates

1. Part 5 series label is confirmed centrally in PROJECT_BIBLE.md as `LEARNING FROM DATA • DNAI-XXX`.
2. No image generation or reader pages were created in this pass. The later author-selected DNAI-064/DNAI-074 evaluation is authorised separately.
3. Book-wide visual production remains separately gated by VISUAL_PRODUCTION_PLAN.md.

## 8. Next step

Pass 8 is accepted. Pass 9 — Part 6A (DNAI-076–84) is complete as an editorial draft. VCA-03 has been completed at the Pass 9 boundary and audits Parts 1–5 plus cumulative repository coherence.
