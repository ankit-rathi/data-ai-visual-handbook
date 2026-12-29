# DNAI-070 — Hypothesis Testing

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from Data and Making Decisions; thirteenth concept.
- **Prerequisites:** DNAI-065 Probability; DNAI-066 Distributions; DNAI-067 Sampling; DNAI-068 Descriptive Statistics; DNAI-069 Estimation and Uncertainty.
- **Previous and next:** DNAI-069 → DNAI-070 → DNAI-071 Correlation, Regression and Causation.
- **Required visual header label:** Part 5 series label remains unconfirmed. Do not invent a label or generate an image.

## 2. Teaching responsibility
- **Teaching shape:** Explanatory / process.
- **Why this concept needs its own page:** Readers need a disciplined way to assess whether an observed result is surprising under a stated statistical model, without treating a threshold as proof.
- **Central idea:** Hypothesis testing compares observed evidence with what a specified null model would typically produce to assess how compatible the evidence is with that model.
- **Beginner-friendly explanation:** A test begins with a **null hypothesis**, which represents a reference claim or model, and an **alternative hypothesis**, which describes a departure of interest. A test statistic summarises how far the observed data are from what the null model expects. The **p-value** is the probability, assuming the null hypothesis and model assumptions, of observing a test statistic at least as extreme as the one obtained. A small p-value may count as evidence against the null model, but it is not the probability that the null hypothesis is true. Researchers may compare the p-value with a preselected significance level, while also considering effect size, uncertainty, study design and practical importance.
- **Why it matters:** Hypothesis testing provides a structured method for evaluating claims, but only when the question, design and assumptions are clear.
- **Example:** A team tests whether a redesigned checkout changes the average completion time. It defines the outcome and null hypothesis before examining the result, then reports the estimated difference and uncertainty alongside the test result.
- **Limits / common confusion:** Statistical significance is not the same as practical importance. A non-significant result does not prove no effect. Repeatedly testing many outcomes or stopping when a result becomes significant can inflate false-positive risk. The test does not fix confounding, selection bias or poor measurement.
- **Remember:** A p-value describes data under a model; it does not tell us the probability that a claim is true.

### Conceptual completeness check
- Explain null and alternative hypotheses.
- Define a p-value accurately and conditionally.
- Distinguish statistical significance, effect size and practical importance.
- Introduce Type I and Type II errors at a high level.
- Recognise the importance of design, assumptions and multiple testing.

## 3. Boundaries and coherence
- **This page teaches:** The logic and interpretation of hypothesis tests, p-values, significance thresholds and error types.
- **It does not teach:** A catalogue of named tests, proof of causation, or detailed experimental design.
- **Earlier ideas:** Probability, distributions, sampling, descriptive statistics and estimation.
- **Later ideas:** Correlation, regression and causation (DNAI-071), experiments (DNAI-072), bias and confounding (DNAI-073).
- **Related boundaries:** DNAI-069 estimates quantities and uncertainty; DNAI-070 assesses evidence relative to a stated null model. DNAI-072 explains how experiments create comparisons that can support causal conclusions. A small p-value alone does not establish causation.
- **Sequence hand-off:** Statistical evidence can reveal relationships, but interpreting those relationships requires care about association, prediction and causation.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Ask how unusual the observed result would be if the null model were a reasonable description.
- **Main visual:** A reference distribution under the null hypothesis, an observed test statistic in a tail, and a shaded region representing outcomes at least as extreme. Add a concise note that the p-value is conditional on the null model.
- **Reading path:** State null model → imagine its expected distribution → locate observed result → assess tail probability → interpret with context.
- **Essential labels:** NULL HYPOTHESIS; OBSERVED RESULT; TEST STATISTIC; P-VALUE; SIGNIFICANCE LEVEL.
- **Takeaway:** A p-value measures compatibility with a null model—not the probability that the hypothesis is true.
- **Must show:** The p-value is an area under a reference distribution conditional on the null model.
- **Must not imply:** The p-value is the probability the null is true, a measure of effect size, or proof of causation.
- **Omit:** Formula-heavy test derivations and a catalogue of statistical tests.
- **Density:** One reference distribution and one carefully labelled tail; prioritise interpretation over procedure detail.

## 5. Companion reader page
Explain the testing workflow, Type I and Type II errors, significance thresholds, effect size, multiple comparisons and why a non-significant result is not proof of no effect. Use a worked example and explicitly distinguish statistical from practical significance. Link DNAI-069 and DNAI-071–73.

## 6. Review and approval
- Teaching text: Author-approved for editorial content.
- Architecture and boundary review: Author-approved as part of the integrated Part 5 sequence.
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 27 December 2026.

## 7. Production record
Editorial content and visual direction author-approved. Part 5 series label remains unconfirmed; visual production is not released.
