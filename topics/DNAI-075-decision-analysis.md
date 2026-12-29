# DNAI-075 — Decision Analysis

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from Data and Making Decisions; eighteenth and final concept.
- **Prerequisites:** DNAI-058 Analytics; DNAI-059 Measurement, Metrics and KPIs; DNAI-064 Calculus, Gradients and Optimisation; DNAI-065 Probability; DNAI-069 Estimation and Uncertainty; DNAI-070 Hypothesis Testing; DNAI-071 Correlation, Regression and Causation; DNAI-072 Experiments and A/B Testing; DNAI-073 Bias and Confounding; DNAI-074 Forecasting and Time Series.
- **Previous and next:** DNAI-074 → DNAI-075 → DNAI-076 Artificial Intelligence, Machine Learning and Deep Learning.
- **Required visual header label:** Part 5 series label remains unconfirmed. Do not invent a label or generate an image.

## 2. Teaching responsibility
- **Teaching shape:** System / comparative.
- **Why this concept needs its own page:** Evidence does not make a decision by itself. Readers need a framework for comparing actions when outcomes, constraints, values and uncertainty matter.
- **Central idea:** Decision analysis structures a choice among alternatives by making objectives, consequences, uncertainty, trade-offs and preferences explicit.
- **Beginner-friendly explanation:** A decision begins with a question and a set of feasible **alternatives**. Each alternative can lead to different outcomes depending on uncertain events or future conditions. Decision analysis makes the relevant objectives and consequences explicit, estimates likelihoods where evidence permits, and considers the value or cost of outcomes. A decision table or decision tree can organise alternatives and possible outcomes. When a single objective and defensible values are available, expected value can compare options under uncertainty. In real decisions, several objectives may conflict, constraints may rule out options, and people may value outcomes differently. Evidence informs the choice; it does not remove the need to state preferences, responsibilities and acceptable risk.
- **Why it matters:** A transparent decision process makes trade-offs visible and helps teams explain why an action was chosen and what would cause them to reconsider it.
- **Example:** A retailer must choose whether to expand inventory before a seasonal period. It compares low, medium and high demand scenarios, estimates the consequences of stockouts and excess inventory, considers cash constraints and selects an option that balances expected return with downside risk.
- **Limits / common confusion:** Expected value is not always the best choice when outcomes are highly unequal, irreversible or affect different people. Probabilities may be uncertain, values may be contested and some consequences are difficult to quantify. Decision analysis is not an algorithm that decides what matters.
- **Remember:** Data informs decisions; objectives, constraints and values determine what counts as a good choice.

### Conceptual completeness check
- Distinguish evidence, prediction, recommendation and decision.
- Identify alternatives, objectives, constraints and consequences.
- Explain how uncertainty affects possible outcomes.
- Introduce expected value and decision trees without treating them as universal answers.
- Recognise trade-offs, risk tolerance, fairness and accountability.

## 3. Boundaries and coherence
- **This page teaches:** A structured framework for choosing among alternatives under uncertainty, including objectives, consequences, constraints and trade-offs.
- **It does not teach:** A full catalogue of optimisation algorithms, business strategy frameworks, organisational governance or automated decision systems.
- **Earlier ideas:** Analytics, metrics, mathematics, probability, statistics, experiments, bias and forecasting.
- **Later ideas:** Part 6 begins with AI, machine learning and deep learning; those methods learn patterns from data but do not replace the need to frame decisions and evaluate consequences.
- **Related boundaries:** DNAI-064 covers mathematical optimisation—improving an objective under a mathematical formulation. DNAI-075 covers the broader decision context, including which objectives matter, what trade-offs are acceptable and how uncertainty affects alternatives. DNAI-058 introduces prescriptive analytics as a question type; this page teaches the decision-analysis framework. DNAI-043 and DNAI-057 cover operational ownership and data stewardship, not the choice framework itself.
- **Sequence hand-off:** Part 5 ends with the reasoning needed to turn evidence into choices. Part 6 now asks how machines can learn patterns from data to support some of those tasks.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A decision connects alternatives to uncertain outcomes and evaluates them against explicit objectives and constraints.
- **Main visual:** A compact decision tree or decision table with two alternatives, a few possible future states, outcome consequences and a visible trade-off. Keep probabilities illustrative and clearly labelled as estimates, not facts.
- **Reading path:** Decision question → alternatives → uncertain outcomes → consequences → objectives and trade-offs → chosen action and review trigger.
- **Essential labels:** OBJECTIVES; ALTERNATIVES; UNCERTAIN OUTCOMES; CONSEQUENCES; TRADE-OFF.
- **Takeaway:** A good decision makes its evidence, assumptions, objectives and trade-offs visible.
- **Must show:** The same evidence can support different choices when objectives, constraints or risk preferences differ.
- **Must not imply:** Data or expected value alone determines the correct decision, all consequences can be quantified, or prescriptive analytics removes human responsibility.
- **Omit:** Advanced optimisation mathematics, vendor decision engines and exhaustive decision-tree notation.
- **Density:** One small decision structure with clearly distinct alternatives and consequences; avoid a dense business framework.

## 5. Companion reader page
Develop the example with a decision table or tree. Explain expected value, sensitivity to assumptions, constraints, multi-objective trade-offs, risk tolerance and the need to revisit decisions when evidence changes. Distinguish a recommendation from the accountable act of deciding. Link DNAI-058, DNAI-064, DNAI-069, DNAI-072 and DNAI-074.

## 6. Review and approval
- Teaching text: Author-approved for editorial content.
- Architecture and boundary review: Author-approved as part of the integrated Part 5 sequence.
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 27 December 2026.

## 7. Production record
Editorial content and visual direction author-approved. Part 5 series label remains unconfirmed; visual production is not released.
