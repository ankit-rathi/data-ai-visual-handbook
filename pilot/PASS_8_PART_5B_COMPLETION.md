# Pass 8 — Part 5B: Statistical Reasoning, Evidence and Decisions

**Date:** 27 December 2026  
**Status:** Editorial drafts prepared; awaiting author review.  
**Scope:** FND-68–75, plus Part 5 overview and recap.  
**Previous checkpoint:** Pass 7 Part 5A (FND-58–67) reviewed and editorially approved in this checkpoint.  
**Architecture:** Canonical order and IDs preserved.

## 1. Deliverables

| Topic | Primary teaching responsibility |
|---|---|
| [FND-68 — Descriptive Statistics](../topics/FND-68-descriptive-statistics.md) | Summarise observed data through centre, spread, position and shape without overclaiming beyond the observations. |
| [FND-69 — Estimation and Uncertainty](../topics/FND-69-estimation-and-uncertainty.md) | Use sample evidence to estimate population quantities and communicate sampling uncertainty. |
| [FND-70 — Hypothesis Testing](../topics/FND-70-hypothesis-testing.md) | Assess how compatible observed evidence is with a specified null model. |
| [FND-71 — Correlation, Regression and Causation](../topics/FND-71-correlation-regression-and-causation.md) | Separate association, relationship modelling and causal claims. |
| [FND-72 — Experiments and A/B Testing](../topics/FND-72-experiments-and-ab-testing.md) | Use assignment to conditions and measured outcomes to create controlled comparisons. |
| [FND-73 — Bias and Confounding](../topics/FND-73-bias-and-confounding.md) | Recognise systematic distortion and alternative explanations that undermine conclusions. |
| [FND-74 — Forecasting and Time Series](../topics/FND-74-forecasting-and-time-series.md) | Use time-ordered patterns to estimate future values while communicating uncertainty. |
| [FND-75 — Decision Analysis](../topics/FND-75-decision-analysis.md) | Compare alternatives using objectives, constraints, uncertain outcomes and trade-offs. |

Part-level pages:
- [Part 5 overview](../parts/part-05-overview.md)
- [Part 5 recap](../parts/part-05-recap.md)

All eight topic blueprints and both Part pages are editorial drafts. No images or reader pages were generated.

## 2. Pass 7 review and approval

The author requested review and approval of work completed to date if it aligned with the book's vision and principles. FND-58–67 were reviewed as one sequence against the canonical architecture, Project Bible, Part 4 → Part 5 hand-off and the Part 5B scope.

**Editorial decision: FND-58–67 teaching text and visual direction are approved.** The sequence is coherent and beginner-oriented; no concept addition, removal, merge, split, renumbering or reordering is justified.

Approval is limited to intellectual content and concept-specific visual direction. The Part 5 series label remains unconfirmed in PROJECT_BIBLE.md; therefore exact visual identity cannot yet be finalised and image generation remains blocked.

## 3. Part 5B learning progression

- **FND-67 → FND-68:** move from selecting a sample to describing the observations it contains.
- **FND-68 → FND-69:** move from describing observed data to estimating a population quantity with uncertainty.
- **FND-69 → FND-70:** move from interval estimation to evaluating evidence against a stated null model.
- **FND-70 → FND-71:** move from statistical evidence to interpreting relationships and the stronger requirements of causal claims.
- **FND-71 → FND-72:** introduce experiments as a design for creating more credible causal comparisons.
- **FND-72 → FND-73:** examine bias and confounding that can still distort observational and experimental evidence.
- **FND-73 → FND-74:** move from assessing evidence quality to estimating future values from time-ordered observations.
- **FND-74 → FND-75:** forecasts provide uncertain evidence about possible futures; decision analysis combines evidence with objectives, constraints and consequences.
- **FND-75 → FND-76:** the reader enters machine learning with a foundation in problem framing, mathematics, statistics, uncertainty and accountable decisions.

## 4. Important boundaries protected

- Descriptive statistics summarise observed data; estimation makes claims about population quantities.
- Standard deviation describes spread among observations; standard error describes sampling variability of an estimator under assumptions.
- A confidence interval has a long-run coverage interpretation; it is not a probability statement about a fixed parameter after the interval is computed.
- A p-value is conditional on the null model and its assumptions; it is not the probability that the null hypothesis is true.
- Correlation describes association; regression models relationships; neither is automatically causal.
- Random sampling determines which units are observed; random assignment determines which condition study units receive.
- Bias is broader than confounding. Confounding is one specific problem in causal interpretation.
- Statistical/data bias in Part 5 is distinct from fairness and societal/model bias in FND-126.
- Forecasting estimates future values; it does not explain causes or decide what action should be taken.
- Mathematical optimisation improves a defined objective; decision analysis makes the broader objectives, constraints, consequences and values explicit.
- Part 5 introduces temporal leakage as a basic evaluation hazard; FND-86 treats data leakage in the ML lifecycle.
- Part 5 prescriptive analytics frames action questions; FND-75 supplies the decision-analysis framework without claiming that data or expected value determines what matters.

## 5. Part 5 overview and recap

The overview introduces the learning journey in five stages: analytical questions and measurement; mathematical language; probability and observed data; evidence and relationships; forecasting and choices.

The recap reconstructs the complete reasoning path and gives the reader a practical evidence-check sequence. It is a synthesis, not a duplicate Table of Contents or a second teaching of every concept.

Both Part pages remain drafts pending author review.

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

1. Author review of FND-68–75 and Part 5 overview/recap.
2. Part 5 series label remains to be confirmed centrally in PROJECT_BIBLE.md; do not invent it.
3. After author review, integrate requested changes and update approval statuses.
4. No image generation or reader pages in this pass.
5. Book-wide visual production remains separately gated by VISUAL_PRODUCTION_PLAN.md.

## 8. Next step

Review Pass 8 as a connected sequence, especially the interpretation of confidence intervals and p-values, the distinction between association and causation, sampling versus random assignment, bias versus confounding, and the hand-off from forecasting to decision analysis. After the author checkpoint, proceed to Pass 9 — Part 6A (FND-76–84). VCA-03 is scheduled at the Pass 9 boundary and will audit Parts 1–5 plus cumulative repository coherence.
