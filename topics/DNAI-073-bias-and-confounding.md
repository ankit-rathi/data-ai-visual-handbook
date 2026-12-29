# DNAI-073 — Bias and Confounding

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from Data and Making Decisions; sixteenth concept.
- **Prerequisites:** DNAI-067 Sampling; DNAI-069 Estimation and Uncertainty; DNAI-071 Correlation, Regression and Causation; DNAI-072 Experiments and A/B Testing.
- **Previous and next:** DNAI-072 → DNAI-073 → DNAI-074 Forecasting and Time Series.
- **Required visual header label:** Part 5 series label remains unconfirmed. Do not invent a label or generate an image.

## 2. Teaching responsibility
- **Teaching shape:** Explanatory / comparative.
- **Why this concept needs its own page:** More data and more sophisticated models cannot guarantee sound conclusions when evidence is systematically distorted or alternative explanations are ignored.
- **Central idea:** Bias is a systematic distortion in data, measurement, selection or analysis; confounding occurs when a third factor is related to both a possible cause and an outcome, making their relationship difficult to interpret.
- **Beginner-friendly explanation:** **Bias** is not simply a personal opinion. In data analysis it often means a systematic process that pushes observations or estimates away from the quantity we want to understand. Selection bias occurs when inclusion in a dataset depends on factors related to the question. Measurement bias occurs when a measurement process consistently records values inaccurately. **Confounding** is a particular problem in causal reasoning: a third variable is associated with both the exposure and outcome and can create or distort their observed relationship. For example, temperature can influence both ice-cream sales and swimming activity, making their association a poor basis for claiming one causes the other. Random assignment can reduce confounding on average in experiments, while observational studies need careful design, subject knowledge and assumptions.
- **Why it matters:** Recognising bias and confounding prevents confident conclusions from evidence that does not support them.
- **Example:** A customer satisfaction survey sent only to people who recently contacted support excludes many customers and may overstate the frequency of service problems. The result reflects both satisfaction and the selection process.
- **Limits / common confusion:** Bias has several meanings across statistics, machine learning and social fairness. This page focuses on statistical/data bias and confounding; fairness and societal impacts are treated in DNAI-126. Adjusting for variables indiscriminately can introduce new bias, and measured-variable adjustment cannot remove unknown or poorly measured confounding automatically.
- **Remember:** More observations reduce some random variation; they do not automatically remove systematic distortion.

### Conceptual completeness check
- Distinguish random error from systematic bias.
- Explain selection and measurement bias with examples.
- Explain confounding as an alternative explanation in causal analysis.
- Connect random assignment to reducing confounding on average.
- Recognise limits of statistical adjustment and the multiple meanings of bias.

## 3. Boundaries and coherence
- **This page teaches:** Statistical/data bias, selection and measurement mechanisms, and confounding in causal interpretation.
- **It does not teach:** The full discipline of algorithmic fairness, protected-group analysis, social discrimination or a catalogue of causal adjustment methods.
- **Earlier ideas:** Sampling, estimation, correlation, causation and experiments.
- **Later ideas:** Forecasting and decision analysis; fairness and bias in AI appears separately in Part 9.
- **Related boundaries:** DNAI-067 covers sample selection as one source of bias; DNAI-071 introduces confounding; DNAI-072 explains why random assignment helps. DNAI-126 addresses fairness and societal/model bias, not merely statistical confounding.
- **Sequence hand-off:** After examining threats to valid evidence, the reader can consider how past observations are used to estimate future values over time.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A misleading observed relationship can arise because the data collection or measurement process is systematically distorted, or because a third factor influences both variables.
- **Main visual:** A three-variable causal sketch: a confounder points to both an apparent exposure and an outcome. Beside it, show a simple selection/measurement example such as a survey that misses a group.
- **Reading path:** Intended question → data/measurement process → observed relationship → possible distortion → cautious conclusion.
- **Essential labels:** BIAS; SELECTION; MEASUREMENT; CONFOUNDER; OUTCOME.
- **Takeaway:** Check how evidence was produced and what else could explain the pattern before trusting a conclusion.
- **Must show:** Confounding as a distinct mechanism, not a synonym for every kind of bias.
- **Must not imply:** All bias is confounding, randomisation removes every problem, or statistical bias is identical to fairness bias.
- **Omit:** Advanced causal diagrams, adjustment formulae and full fairness frameworks.
- **Density:** One clear confounding example plus one compact bias pathway; do not crowd the page with a taxonomy.

## 5. Companion reader page
Explain selection, non-response, measurement and survivorship bias; distinguish these from confounding and random error. Discuss why randomisation helps, why observational adjustment depends on assumptions, and why adding variables indiscriminately can be harmful. Explicitly signpost DNAI-126 for fairness and societal/model bias. Link DNAI-067, DNAI-071, DNAI-072 and DNAI-126.

## 6. Review and approval
- Teaching text: Author-approved for editorial content.
- Architecture and boundary review: Author-approved as part of the integrated Part 5 sequence.
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 27 December 2026.

## 7. Production record
Editorial content and visual direction author-approved. Part 5 series label remains unconfirmed; visual production is not released.
