# DNAI-092 — Model Evaluation and Calibration

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-092 — Model Evaluation and Calibration
- **Part / position:** Part 6 — Machine learning; seventeenth concept.
- **Required visual header label:** `MACHINE LEARNING • DNAI-092`.
- **Prerequisites:** DNAI-069 Estimation and Uncertainty; DNAI-070 Hypothesis Testing; DNAI-081 Training, Validation and Test Data; DNAI-084 Generalisation; DNAI-088 Classification and Regression.
- **Previous and next:** DNAI-091 → DNAI-092 → DNAI-093.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / foundational.
- **Why this concept needs its own page:** A model's apparent quality depends on how it is evaluated. Readers need to connect metrics to the task and consequences, and distinguish ranking/correctness from the reliability of predicted probabilities.
- **Central idea:** Model evaluation compares predictions with relevant outcomes using measures suited to the task; calibration asks whether predicted probabilities correspond to observed frequencies.
- **Beginner-friendly explanation:** **Model evaluation** examines how well predictions match outcomes on data kept separate from parameter fitting. During development, a **validation set** is often checked repeatedly to compare models and tune choices; this repeated use means its result is part of development evidence, not a final independent estimate. After major choices are settled, a separate **test set** can provide a final estimate. The right measure depends on the task and the cost of different errors. For classification, accuracy may be useful in some settings, but precision and recall can matter more when false alarms and missed cases have different consequences. For regression, measures of numerical error show how far estimates are from observed values. No single score describes every aspect of performance. A model that outputs probabilities raises a further question: are those probabilities reliable? **Calibration** compares predicted probabilities with what happens across cases receiving similar predictions. If a group of cases receives a predicted probability around 0.8, a well-calibrated model should see the event occur roughly 80% of the time in that group over an appropriate sample. This is a statement about groups of cases, not a guarantee for one individual prediction.
- **Why it matters:** Evaluation provides evidence about whether a model is useful for its intended decision. Calibration matters when people or systems rely on predicted probabilities to compare risk, set thresholds or plan action.
- **Example:** A model estimates whether a delivery will be late. The company examines missed late deliveries and unnecessary alerts, not only the percentage of correct classifications. It also checks whether deliveries assigned a 70% chance of being late are late about 70% of the time across a sufficiently large group.
- **Limits / common confusion:** A high overall score can hide poor performance on important cases or groups. Metrics depend on data quality, sample size, representativeness and the decision threshold. Calibration does not guarantee strong ranking or good decisions; a model can be calibrated but not very discriminating, or rank cases well while its probabilities are poorly calibrated.
- **What the reader should remember:** Choose evaluation measures for the task and its error costs; check probability calibration when predicted confidence is used.

### Conceptual completeness check
- Explain the distinct roles of validation evidence during development and a final held-out test estimate.
- Connect metrics to the target task and consequences of errors.
- Distinguish classification and regression evaluation at a conceptual level.
- Explain calibration as agreement between predicted probabilities and observed frequencies across groups.
- Recognise that one score cannot establish overall usefulness.

## 3. Boundaries and coherence
- **This page teaches:** Task-aligned evaluation, classification/regression error measures at a high level, and probability calibration.
- **It does not teach:** A full metric catalogue, detailed statistical confidence intervals, fairness auditing, causal evaluation or business decision analysis.
- **Earlier ideas:** DNAI-069 and DNAI-070 provide uncertainty and evidence foundations; DNAI-081 defines data splits; DNAI-084 introduces generalisation; DNAI-088 defines task types.
- **Later ideas:** DNAI-093 moves from evaluation into production use and monitoring.
- **Related boundaries:** DNAI-075 concerns decisions and consequences; this page measures predictive model behaviour. DNAI-073 concerns statistical bias/confounding; societal fairness is treated in Part 9. DNAI-087 covers changing conditions; DNAI-093 covers operational monitoring and feedback.
- **Sequence hand-off:** Offline evidence is not the end of a model's lifecycle. The next concept examines how a model is put into a real workflow and monitored.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Predictions are compared with outcomes using task-relevant measures; predicted probabilities need a separate reliability check against observed frequencies.
- **Main visual:** A model's probability estimates grouped into a few ranges, with the proportion of observed outcomes beside each range. A small secondary cue can show that task errors have different consequences, without adding a metric catalogue.
- **Reading path:** Prediction → compare with outcome → task-specific performance → probability group → predicted versus observed frequency → calibration.
- **Essential labels:** PREDICTED PROBABILITY; OBSERVED FREQUENCY; EVALUATION; CALIBRATION.
- **Takeaway:** Evaluation asks how well predictions work; calibration asks whether predicted probabilities match observed frequencies.
- **Must show:** Calibration is assessed across groups, not as a guarantee for an individual case; validation supports development while the final test remains held out; metrics depend on the task and error consequences.
- **Must not imply:** A high score proves usefulness; calibration is the same as accuracy; one metric suits every problem.
- **Omit:** Dense formulae, metric leaderboards and threshold-optimisation procedures.
- **Density intention:** One clear reliability comparison with a small number of probability groups; keep the visual distinction between evaluation and calibration explicit.

## 5. Companion reader page
Explain precision/recall and numerical error with small examples, decision thresholds, calibration plots, sample-size limitations and the distinction between ranking and probability reliability. Link DNAI-069, DNAI-070, DNAI-073, DNAI-081, DNAI-084, DNAI-087, DNAI-088 and DNAI-093.

## 6. Review and approval
- Teaching text: Author-approved after integrated Part 6 review, including the validation/test distinction.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit.
- Visual brief: Author-approved after integrated Part 6 review.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-092`. Image generation remains subject to the separate book-wide production gates.
