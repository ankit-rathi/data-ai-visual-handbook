# DNAI-086 — Data Leakage

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-086 — Data Leakage
- **Part / position:** Part 6 — Machine learning; eleventh concept.
- **Required visual header label:** `MACHINE LEARNING • DNAI-086`.
- **Prerequisites:** DNAI-077 ML Problem Framing, Labels and Features; DNAI-081 Training, Validation and Test Data; DNAI-082 Models, Parameters, Loss and Objectives.
- **Previous and next:** DNAI-085 → DNAI-086 → DNAI-087.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / failure mode.
- **Why this concept needs its own page:** A model can achieve impressive evaluation results when its development process has accidentally given it information that would not be available in real use, or when evaluation data has influenced model development. Readers need to recognise this hidden source of false confidence.
- **Central idea:** Data leakage occurs when information that should not be available to a model or evaluation process crosses into training or development in a way that makes measured performance misleading.
- **Beginner-friendly explanation:** A model should learn only from information that would legitimately be available when it is expected to make a prediction. **Data leakage** happens when information from outside that boundary enters the model's inputs or development process. One form is **target leakage**: a feature contains the answer itself, or a clue created after the outcome occurred. Another form is **time leakage**: a model uses information that becomes available only after the prediction would have to be made. **Evaluation leakage** can happen when information from validation or test data influences model choices, or when related records are split across training and evaluation in a way that makes the test easier than real deployment. Preprocessing before a split can also allow information from held-out data to influence transformations. The result is often an evaluation score that looks better than the model's real-world performance.
- **Why it matters:** Leakage can hide weaknesses during development. The problem may only become visible after deployment, when future information or duplicated examples are no longer available.
- **Example:** A bank wants to flag a transaction at the moment it occurs. A feature recording whether the transaction was later confirmed as fraud would reveal information from the future. A model trained with that feature may score exceptionally well in testing but cannot use it at the actual prediction time.
- **Limits / common confusion:** A feature is not leakage simply because it is strongly predictive; the key question is whether it is legitimately available at prediction time and appropriate for the intended task. Leakage differs from ordinary overfitting, although both can produce poor real-world performance. Correct splitting depends on the data structure: time, person, household, device or other related groups may need to stay together.
- **What the reader should remember:** A trustworthy evaluation must mimic the information that would really be available when the model is used.

### Conceptual completeness check
- Explain prediction-time boundaries.
- Distinguish target/time leakage from contamination of evaluation.
- Show why leakage creates misleadingly high results.
- Connect leakage prevention to valid train/validation/test design.
- Avoid treating every predictive feature as leakage.

## 3. Boundaries and coherence
- **This page teaches:** Information leakage into model inputs, training or evaluation; prediction-time and data-splitting discipline.
- **It does not teach:** Privacy breaches, cybersecurity exfiltration, general data access control or all forms of statistical bias.
- **Earlier ideas:** DNAI-077 introduces prediction-time feature availability; DNAI-081 defines training, validation and test roles; DNAI-085 distinguishes fitting problems.
- **Later ideas:** DNAI-087 covers changing data conditions; DNAI-092 covers evaluation and calibration.
- **Related boundaries:** DNAI-077 gives the initial warning about future information; this page develops leakage mechanisms. DNAI-081 explains the purpose of splits; this page explains how a careless split can invalidate them. DNAI-073 covers statistical bias and confounding, not information contamination.
- **Sequence hand-off:** Even a leakage-free model can lose usefulness when the conditions in which it operates change. The next concept examines those changes.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A prediction has an information cut-off. Inputs available before the cut-off are legitimate candidates; information that arrives after the outcome or prediction point must not flow backward into the model.
- **Main visual:** A clear timeline for a transaction decision. Show the prediction moment, information legitimately available then, and a later outcome/confirmation that must remain outside the feature set. A small warning cue can show the misleadingly high test result that leakage creates.
- **Reading path:** Real-world question → prediction-time boundary → valid inputs → later information leaking backward → misleading evaluation.
- **Essential labels:** PREDICTION TIME; AVAILABLE INPUTS; LATER OUTCOME; LEAKAGE; MISLEADING SCORE.
- **Takeaway:** If a model sees information it would not have at prediction time, its evaluation cannot be trusted.
- **Must show:** A future or improperly held-out fact crossing the prediction/evaluation boundary.
- **Must not imply:** Every strong feature is leakage; all leakage is a privacy or security breach; a high score proves a model is useful.
- **Omit:** Detailed validation techniques, security controls, complex data-splitting diagrams and feature-engineering catalogues.
- **Density intention:** One time-bound example with an unmistakable cut-off; keep the distinction between valid and leaked information visually dominant.

## 5. Companion reader page
Explain target leakage, time leakage, preprocessing leakage and related-record contamination at a beginner level. Discuss time-aware and group-aware splitting, fitting transformations only on training data, and protecting the test set from repeated tuning. Link DNAI-077, DNAI-081, DNAI-085, DNAI-087 and DNAI-092.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-086`; image generation remains subject to the separate book-wide production gates.
