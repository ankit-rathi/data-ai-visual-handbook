# DNAI-088 — Classification and Regression

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-088 — Classification and Regression
- **Part / position:** Part 6 — Machine learning; thirteenth concept.
- **Required visual header label:** `MACHINE LEARNING • DNAI-088`.
- **Prerequisites:** DNAI-077 ML Problem Framing, Labels and Features; DNAI-078 Supervised Learning; DNAI-082 Models, Parameters, Loss and Objectives.
- **Previous and next:** DNAI-087 → DNAI-088 → DNAI-089.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / foundational.
- **Why this concept needs its own page:** Supervised learning can predict different kinds of targets. Readers need a simple distinction between predicting a category and predicting a numerical quantity before examining particular model families.
- **Central idea:** Classification predicts a category or class; regression predicts a numerical value. The task is determined by the target and intended use, not by the name of the algorithm alone.
- **Beginner-friendly explanation:** In **classification**, a model predicts which category an example belongs to—for instance, whether a message is spam or not spam, or which product category an image shows. A model may produce a score or probability for each class, after which a decision rule or threshold is used to choose a class. In **regression**, a model predicts a numerical quantity, such as a delivery time, house price or expected demand. The number may be approximate and uncertain; it is not necessarily an exact physical measurement. Both are common forms of supervised learning because training examples have known target labels or values. The same broad model family can sometimes be adapted to different task types, but the target, loss, output and evaluation need to match the task.
- **Why it matters:** Choosing the right task framing determines what the model predicts, what errors mean and how its performance should be evaluated.
- **Example:** A delivery company may ask “Will this parcel be late?” (classification: a category) or “How many minutes late will it be?” (regression: a number). The questions are related, but their outputs and evaluation criteria differ.
- **Limits / common confusion:** A classification probability is not automatically well calibrated or a guarantee that the selected class is correct. A regression estimate is not certainty about an exact future value. Categories may be imbalanced and numerical errors may have different practical costs.
- **What the reader should remember:** Classification predicts which kind; regression predicts how much.

### Conceptual completeness check
- Distinguish categorical targets from numerical targets.
- Explain that classification may produce scores/probabilities before a class decision.
- Explain why regression estimates a quantity rather than a category.
- Connect the task definition to evaluation and error consequences.
- Avoid implying that one task type is inherently better or more advanced.

## 3. Boundaries and coherence
- **This page teaches:** The supervised task distinction between classification and regression.
- **It does not teach:** Detailed classifier/regressor algorithms, all possible target structures, classification thresholds in depth or a metric catalogue.
- **Earlier ideas:** DNAI-077 defines labels and features; DNAI-078 introduces supervised learning; DNAI-082 defines model objectives.
- **Later ideas:** DNAI-090 covers decision trees and ensembles; DNAI-092 covers evaluation and calibration.
- **Related boundaries:** DNAI-078 explains how labelled examples are used; this page explains two common kinds of supervised target. DNAI-092 owns how task performance is measured. DNAI-075 decision analysis concerns choosing actions, not predicting the target itself.
- **Sequence hand-off:** With these prediction tasks clear, readers can examine methods that discover groups and compressed representations without a supplied target label.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** The same real-world examples can be framed with different target questions: assign a category or estimate a number.
- **Main visual:** A paired delivery example. One side sorts parcels into on-time/late classes; the other estimates minutes of delay on a numerical scale.
- **Reading path:** Question → target type → model output → how the output is interpreted.
- **Essential labels:** CLASSIFICATION; CATEGORY; REGRESSION; NUMBER / VALUE; TARGET.
- **Takeaway:** Classification predicts a class; regression predicts a numerical quantity.
- **Must show:** The output type—not a particular algorithm—is what distinguishes the tasks.
- **Must not imply:** A predicted class is always certain; a regression estimate is exact; classification and regression are separate algorithm families in every case.
- **Omit:** Algorithm names, metric formulas and neural-network diagrams.
- **Density intention:** One paired example with clearly contrasted outputs; avoid turning the page into a model catalogue.

## 5. Companion reader page
Explain categorical versus numerical targets, class scores and decision thresholds, numerical estimates and task-dependent error costs. Link DNAI-077, DNAI-078, DNAI-082, DNAI-090 and DNAI-092.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-088`; image generation remains subject to the separate book-wide production gates.
