# Part 6 Integrated Review — FND-76–93

**Date:** 28 December 2026  
**Scope:** Pass 9 (FND-76–84), Pass 10 (FND-85–93), Part 6 overview and recap, and the Part 5 → 6 → 7 learning hand-offs.  
**Decision:** Author-approved after integrated review.  
**Architecture:** No change recommended.

## 1. Overall finding

Part 6 aligns with the book's vision and principles. Across FND-76–93, the reader moves from understanding what machine learning is and framing a valid task, through learning approaches and training, to generalisation, failure modes, model families, representations, evaluation and production operation.

The progression is first-principles-led, has a clear teaching responsibility for each concept, and maintains the distinction between learning a model and using a model in a real decision or application. Part 5 provides the necessary mathematical, statistical and decision foundations. Part 7 follows naturally by opening up neural networks and sequence models rather than repeating the Part 6 ML foundations.

No concept split, merge, reorder or addition is justified. The 18 concepts remain in the canonical order.

## 2. Learning-journey review

### A. Establish the field and define a learnable task — FND-76–77

FND-76 creates the necessary map: AI is broader than ML, and ML is broader than deep learning; rule-based AI remains a valid non-ML approach. FND-77 then turns a real-world objective into examples, labels, features, prediction time and intended use.

**Finding:** The sequence prevents beginners from treating AI, ML and deep learning as synonyms or assuming that selecting an algorithm comes before defining the task. FND-77 appropriately warns about future information without taking FND-86's full leakage lesson.

### B. Compare learning approaches and establish development data roles — FND-78–81

FND-78 explains learning from labelled examples; FND-79 introduces structure discovery without supplied target labels; FND-80 introduces action/environment/reward feedback and a learned policy. The boundary between reinforcement-learning agents and agentic applications in Part 8 is explicit. FND-81 then separates fitting, model selection and final held-out evaluation.

**Finding:** The three learning approaches are contrasted without pretending they exhaust every learning paradigm. The train/validation/test concept appears at the right point, before the model/loss/training mechanics.

### C. Connect models, objectives, training and generalisation — FND-82–84

FND-82 defines a model as an input-to-output mapping shaped by parameters, and distinguishes the chosen objective from the wider human goal. FND-83 explains iterative predict–measure–update training. FND-84 correctly makes transfer to unseen examples the goal rather than training-set success.

**Finding:** The mathematical bridge from FND-64 to model parameter updates is sound after one important visual-language clarification recorded below.

### D. Understand failure modes, leakage and changing conditions — FND-85–87

FND-85 separates underfitting, overfitting and regularisation. FND-86 distinguishes invalid or unavailable information entering training/development from ordinary overfitting. FND-87 separates changes in incoming conditions from confirmed deterioration in model performance and avoids treating retraining as an automatic remedy.

**Finding:** The three topics address distinct reasons why a model may fail to perform as intended. FND-87 appropriately notes that drift terminology varies; the book should not overstate a single taxonomy as universal.

### E. Explore task types, model families and representations — FND-88–91

FND-88 distinguishes category prediction from numerical estimation. FND-89 separates clustering from dimensionality reduction. FND-90 introduces feature-based decision trees and the broad logic of bagging and boosting. FND-91 connects mathematical vectors to learned representations while keeping embeddings distinct from search infrastructure and vector databases.

**Finding:** The topic boundaries are coherent. A small qualification has been added to FND-89 so readers do not assume every dimensionality-reduction method is unsupervised.

### F. Evaluate and operate predictive models — FND-92–93

FND-92 connects task-appropriate evaluation with probability calibration. FND-93 distinguishes service reliability from predictive model behaviour and links offline evidence to monitored production use, investigation and controlled updates.

**Finding:** The closing sequence completes the predictive-ML lifecycle without duplicating the later generative-AI operations lesson in FND-111.

## 3. Corrections made during the integrated review

These are targeted teaching clarifications, not changes to the learning architecture.

1. **FND-83 — Gradient versus parameter update.** The teaching text now states that a gradient points toward the steepest local increase in a loss, while a gradient-based optimiser minimising that loss generally updates parameters in the opposite direction. The visual brief no longer groups `GRADIENT / UPDATE` under one ambiguous label. This applies the semantic-fidelity lesson from the earlier visual-note RCA.
2. **FND-89 — Dimensionality reduction and labels.** The teaching text now notes that many common dimensionality-reduction methods are unsupervised, but some use target information. Its defining feature is reducing dimensions, not necessarily the absence of labels.
3. **FND-92 — Validation versus test evidence.** The teaching text now clarifies that validation data is often checked repeatedly to compare and tune choices, while a separate final test set can provide a final estimate after major choices are settled.

No material correction was needed to the core teaching text of the other topics. Minor differences in examples and explanatory depth are concept-led and do not create gaps or redundancies.

## 4. Vision and quality-gate assessment

| Governing principle / gate | Finding |
|---|---|
| First principles before jargon or tools | Pass. The sequence starts with task framing, examples and fundamental model ideas before model-family terminology. |
| Simplicity with sufficient depth | Pass. Explanations are beginner-oriented without hiding the distinctions between labels/features, learning approaches, model/loss/objective, validation/test, overfitting/leakage/shift, evaluation/calibration and service/model monitoring. |
| One worthwhile concept, one clear home | Pass. Related concepts refer to one another without taking over each other's teaching responsibility. |
| Examples clarify rather than decorate | Pass. Examples serve the relevant mental model and are not forced into one repeated story. |
| Limits and uncertainty | Pass. Reward is a proxy; a test score is not a guarantee; clusters depend on representation; embeddings do not prove meaning; calibration is group-level evidence; retraining is not an automatic fix. |
| Concept-led visual direction | Pass. Each topic has a distinct visual responsibility; no compulsory panel count or repeated composition is introduced. Image generation remains separately gated. |
| Connected learning journey | Pass. Prerequisites and adjacent hand-offs are coherent, including FND-64 → FND-83 and FND-93 → FND-94. |
| Companion-page complementarity | Pass. The overview maps the Part; the recap synthesises it; the concept companion-page briefs reserve further explanation and nuance. |
| AI/vendor independence | Pass. No vendor or tool catalogue has been introduced. |
| Truthful statuses and production gates | Pass after integration. Editorial approval is recorded separately from image approval and book-wide production release. |

## 5. Part 6 overview and recap

The Part 6 overview and recap have been reviewed against the final FND-76–93 sequence and are author-approved.

- The **overview** explains why ML follows the evidence and mathematics foundations, then maps the route through the Part without pre-teaching the individual concepts.
- The **recap** reconstructs the end-to-end journey from problem framing through learning, generalisation, evaluation and operations. It synthesises rather than simply listing the concepts.
- The transition into Part 7 is clear: predictive models have been framed, trained, evaluated and operated; the next Part examines neural networks and sequence models and then builds toward generative AI.

## 6. Approval and production status

The author directed the integrated review and requested approval if the work aligned with the book's vision and principles. This review finds that it does.

- Pass 9 — FND-76–84: **Author-approved**. FND-84's prior individual approval is reaffirmed; FND-76–83 are now approved as part of the integrated review.
- Pass 10 — FND-85–93: **Author-approved**.
- Part 6 overview and recap: **Author-approved**.
- Part 6 editorial sequence: **Complete and approved**.
- Part 6 images: Not generated in these passes.
- Book-wide visual production: **Still gated**. Approval of topic teaching texts and visual briefs does not release scaled image generation.
- Deferred FND-54/FND-64 visual revisions and optional FND-44 refinement remain tracked in the separate RCA/rework register and do not block the editorial sequence.

## 7. Handoff to Part 7

FND-93 establishes the production lifecycle for predictive ML. FND-94 begins with neural networks and sequence models, building on deep learning's place within ML from FND-76. Part 7 must now deepen neural-network mechanisms without re-teaching generic model training, evaluation or predictive-model operations already established in Part 6.

**Decision:** Keep the canonical architecture unchanged and proceed to Pass 11 — Part 7A (FND-94–102).
