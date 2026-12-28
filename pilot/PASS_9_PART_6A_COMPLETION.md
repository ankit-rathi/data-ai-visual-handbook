# Pass 9 — Part 6A: Machine Learning Foundations

**Date:** 27 December 2026  
**Status:** Editorial drafts prepared; FND-84 individually author-approved; FND-76–83 still await author review.  
**Scope:** FND-76–84.  
**Author checkpoint:** Pass 8 accepted; its topic blueprints and Part 5 overview/recap are now author-approved.  
**Architecture:** Canonical order and IDs preserved.

## 1. Deliverables

| Topic | Primary teaching responsibility |
|---|---|
| [FND-76 — Artificial Intelligence, Machine Learning and Deep Learning](../topics/FND-76-artificial-intelligence-machine-learning-and-deep-learning.md) | Establish the nested relationship between AI, ML and deep learning, and distinguish rule-based from learned systems. |
| [FND-77 — ML Problem Framing, Labels and Features](../topics/FND-77-ml-problem-framing-labels-and-features.md) | Translate a real-world goal into examples, targets, features, prediction time and intended use. |
| [FND-78 — Supervised Learning](../topics/FND-78-supervised-learning.md) | Explain learning from examples paired with known target labels. |
| [FND-79 — Unsupervised Learning](../topics/FND-79-unsupervised-learning.md) | Explain discovery of structure when explicit target labels are not supplied. |
| [FND-80 — Reinforcement Learning](../topics/FND-80-reinforcement-learning.md) | Explain learning through actions, environment interaction and reward feedback. |
| [FND-81 — Training, Validation and Test Data](../topics/FND-81-training-validation-and-test-data.md) | Distinguish fitting, development choices and final held-out evaluation. |
| [FND-82 — Models, Parameters, Loss and Objectives](../topics/FND-82-models-parameters-loss-and-objectives.md) | Establish the model-as-function, adjustable parameters and the objective being improved. |
| [FND-83 — Model Training and Optimisation](../topics/FND-83-model-training-and-optimisation.md) | Explain the iterative predict–measure–update training loop. |
| [FND-84 — Generalisation](../topics/FND-84-generalisation.md) | Explain transfer from training examples to new, unseen examples. |

No images, reader pages or Part 6 overview/recap were created in this pass. The Part overview and recap are scheduled for Pass 10, after FND-85–93 complete the Part.

## 2. Learning progression

- **FND-75 → FND-76:** The reader moves from evidence-informed decisions to the broad family of AI approaches that can support tasks.
- **FND-76 → FND-77:** The AI/ML map is followed by the practical task of framing a learning problem.
- **FND-77 → FND-78:** Once examples, labels and features are clear, supervised learning shows how labelled examples teach a model.
- **FND-78 → FND-79:** The reader contrasts learning with known target labels against discovering structure without supplied target labels.
- **FND-79 → FND-80:** The next contrast is learning through actions and feedback over time.
- **FND-80 → FND-81:** Having compared learning approaches, the reader examines how data is separated for model development and evaluation.
- **FND-81 → FND-82:** Data roles lead to the model, its adjustable parameters and the objective being optimised.
- **FND-82 → FND-83:** The model/loss mental model leads to the iterative training process.
- **FND-83 → FND-84:** Parameter updates may improve training fit; generalisation asks whether the learned pattern works on new examples.
- **FND-84 → FND-85:** Generalisation is the goal; overfitting, underfitting and regularisation explain common obstacles and responses.

## 3. Boundaries protected

- AI is broader than ML; ML is broader than deep learning. Rule-based AI remains a valid non-ML approach.
- FND-77 owns problem framing, examples, labels and features. It introduces but does not fully teach data leakage; FND-86 owns that topic.
- Supervised, unsupervised and reinforcement learning are distinct learning approaches. Clustering and dimensionality reduction are developed in FND-89; embeddings are developed in FND-91.
- Reinforcement-learning agents interact with an environment to learn a policy. This is not synonymous with agentic AI applications in Part 8.
- Training, validation and test data have separate roles. FND-67 sampling is about selecting observations from a population; FND-81 is about separating data for model development.
- FND-82 defines the model, parameters, loss and objective. FND-83 applies optimisation to update parameters. FND-64 remains the general mathematical foundation.
- Generalisation is transfer to unseen examples under intended conditions. FND-85 owns overfitting/underfitting and regularisation; FND-87 owns distribution shift and model drift; FND-92 owns evaluation metrics and calibration.
- Part 7's neural-network and sequence-model concepts remain later. FND-76 does not pre-teach neural-network internals.

## 4. Vision and quality review

The nine blueprints apply the project's governing principles:
- First-principles definitions before algorithm names or vendor terminology.
- One primary teaching responsibility per concept, with explicit prerequisites and adjacent-topic boundaries.
- Beginner-friendly examples chosen to clarify rather than create a forced recurring story.
- Important limitations retained: labels are imperfect, clusters need interpretation, reward is a proxy, test sets can be contaminated, loss is an objective proxy and test performance is not a guarantee.
- Visual briefs focus on one central mental model and avoid fixed panel grids, word quotas and decorative filler.
- Companion-page briefs reserve explanation and qualifications without duplicating the visual note.
- Part 5 → Part 6 and Part 6 → Part 7 hand-offs remain coherent.

## 5. Open items and production gates

1. Author review of FND-76–83 as a connected sequence. FND-84 has been individually approved by the author; this does not constitute acceptance of the complete Pass 9 batch.
2. The Part 6 series label is author-confirmed in PROJECT_BIBLE.md as `MACHINE LEARNING • FND-XX` and was propagated to the FND-76–83 topic headers on 28 December 2026. This corrects stale label-gate wording only; FND-76–83 remain drafts awaiting author review. Only FND-84 is individually authorised for evaluation-only generation.
3. No image generation or reader-page creation in this pass. The later author-selected FND-84 evaluation is authorised separately.
4. Part 6 overview/recap are deferred to Pass 10 after FND-85–93.
5. Book-wide visual production remains separately gated by VISUAL_PRODUCTION_PLAN.md.

## 6. Next step

Review FND-76–83 as a connected sequence, including learning approaches, data splits and the model–loss–training progression. Pass 10 (FND-85–93) has now been prepared at the author's direction against the current Pass 9 drafts; see [Pass 10](PASS_10_PART_6B_COMPLETION.md). Review both passes as one connected Part 6 journey while keeping their author-approval decisions distinct.
