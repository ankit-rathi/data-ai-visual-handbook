# DNAI-072 — Experiments and A/B Testing

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from Data and Making Decisions; fifteenth concept.
- **Prerequisites:** DNAI-059 Measurement, Metrics and KPIs; DNAI-067 Sampling; DNAI-069 Estimation and Uncertainty; DNAI-070 Hypothesis Testing; DNAI-071 Correlation, Regression and Causation.
- **Previous and next:** DNAI-071 → DNAI-072 → DNAI-073 Bias and Confounding.
- **Required visual header label:** Part 5 series label remains unconfirmed. Do not invent a label or generate an image.

## 2. Teaching responsibility
- **Teaching shape:** Process / comparative.
- **Why this concept needs its own page:** Experiments provide a structured way to compare interventions and, when properly designed, support stronger causal conclusions than observational comparisons.
- **Central idea:** An experiment deliberately assigns different conditions to comparable units and measures the outcomes to estimate the effect of an intervention.
- **Beginner-friendly explanation:** In a controlled experiment, researchers define a question, choose eligible participants or units, specify the intervention and outcome, and assign units to conditions. In a **randomised experiment**, random assignment makes treatment groups comparable on average, including for factors that were not measured, when the design is implemented well. An A/B test is a common form: one group receives version A and another version B, and a predefined outcome is compared. Good experiments define the primary outcome and analysis before looking at results, protect participants, monitor implementation and report uncertainty. Random assignment is different from random sampling: sampling concerns who enters the study; assignment concerns which condition each study unit receives.
- **Why it matters:** A well-designed experiment can help determine whether a change caused an observed difference, supporting better product and policy decisions.
- **Example:** An online service randomly assigns eligible visitors to an existing checkout and a redesigned checkout, then compares completion rates over the same period while monitoring guardrail outcomes such as errors or refunds.
- **Limits / common confusion:** Random assignment does not guarantee perfect balance in a finite sample or fix non-compliance, attrition, interference between participants, poor measurement or unrepresentative recruitment. A/B tests can be misread when many outcomes or repeated peeks are used without an appropriate plan. Some interventions cannot or should not be randomised.
- **Remember:** Random assignment supports causal comparison; it does not make every other study problem disappear.

### Conceptual completeness check
- Distinguish sampling from random assignment.
- Explain treatment, control/comparison groups and outcomes.
- Show why random assignment supports causal inference.
- Introduce primary outcomes, guardrails and implementation checks.
- Recognise ethical, practical and statistical limitations.

## 3. Boundaries and coherence
- **This page teaches:** Experimental logic, random assignment, treatment/comparison groups and the basic A/B testing workflow.
- **It does not teach:** Detailed power calculations, clinical trial regulation, advanced sequential testing or every quasi-experimental method.
- **Earlier ideas:** Measurement, sampling, estimation, hypothesis testing and causal reasoning.
- **Later ideas:** Bias and confounding (DNAI-073), forecasting (DNAI-074) and decision analysis (DNAI-075).
- **Related boundaries:** DNAI-067 selects the sample; DNAI-072 assigns sampled units to conditions. DNAI-071 explains why association alone is insufficient for causal claims. DNAI-073 studies the ways comparisons can still be distorted.
- **Sequence hand-off:** Even with a sound design, researchers must examine systematic distortions and alternative explanations that can affect evidence.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Eligible units are assigned to comparable conditions, receive different treatments and have outcomes compared.
- **Main visual:** A clear experiment flow: eligible units → random assignment → A and B groups → defined intervention → measured outcome → comparison with uncertainty. Include one small note distinguishing sampling from assignment.
- **Reading path:** Question and population → assignment → intervention → measurement → comparison.
- **Essential labels:** ELIGIBLE UNITS; RANDOM ASSIGNMENT; CONTROL / A; TREATMENT / B; OUTCOME.
- **Takeaway:** Random assignment helps make a fair comparison, but careful measurement and execution still matter.
- **Must show:** Assignment happens after units enter the study; it is not the same as selecting a representative sample.
- **Must not imply:** Randomisation fixes every bias, every A/B test is ethical, or a statistically significant difference is automatically important.
- **Omit:** Advanced formulae, software-specific experimentation platforms and exhaustive experimental designs.
- **Density:** One experiment flow with a clear group comparison and one caution; do not add unrelated statistical tests.

## 5. Companion reader page
Explain control and treatment groups, random assignment, primary outcomes, guardrail metrics, practical significance, sample selection, non-compliance, attrition and ethical constraints. Include a simple A/B example and clarify when observational or quasi-experimental evidence may be necessary. Link DNAI-067, DNAI-069–71 and DNAI-073.

## 6. Review and approval
- Teaching text: Author-approved for editorial content.
- Architecture and boundary review: Author-approved as part of the integrated Part 5 sequence.
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 27 December 2026.

## 7. Production record
Editorial content and visual direction author-approved. Part 5 series label remains unconfirmed; visual production is not released.
