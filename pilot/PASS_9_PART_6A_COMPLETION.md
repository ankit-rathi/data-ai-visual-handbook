# Pass 9 — Part 6A: Machine Learning Foundations

**Date:** 27 December 2026  
**Status:** Author-approved on 28 December 2026 after integrated review with Pass 10. DNAI-084's prior individual approval is reaffirmed.  
**Scope:** DNAI-076–84.  
**Author checkpoint:** Pass 8 accepted; its topic blueprints and Part 5 overview/recap are now author-approved.  
**Architecture:** Canonical order and IDs preserved.

## 1. Deliverables

| Topic | Primary teaching responsibility |
|---|---|
| [DNAI-076 — Artificial Intelligence, Machine Learning and Deep Learning](../topics/DNAI-076-artificial-intelligence-machine-learning-and-deep-learning.md) | Establish the nested relationship between AI, ML and deep learning, and distinguish rule-based from learned systems. |
| [DNAI-077 — ML Problem Framing, Labels and Features](../topics/DNAI-077-ml-problem-framing-labels-and-features.md) | Translate a real-world goal into examples, targets, features, prediction time and intended use. |
| [DNAI-078 — Supervised Learning](../topics/DNAI-078-supervised-learning.md) | Explain learning from examples paired with known target labels. |
| [DNAI-079 — Unsupervised Learning](../topics/DNAI-079-unsupervised-learning.md) | Explain discovery of structure when explicit target labels are not supplied. |
| [DNAI-080 — Reinforcement Learning](../topics/DNAI-080-reinforcement-learning.md) | Explain learning through actions, environment interaction and reward feedback. |
| [DNAI-081 — Training, Validation and Test Data](../topics/DNAI-081-training-validation-and-test-data.md) | Distinguish fitting, development choices and final held-out evaluation. |
| [DNAI-082 — Models, Parameters, Loss and Objectives](../topics/DNAI-082-models-parameters-loss-and-objectives.md) | Establish the model-as-function, adjustable parameters and the objective being improved. |
| [DNAI-083 — Model Training and Optimisation](../topics/DNAI-083-model-training-and-optimisation.md) | Explain the iterative predict–measure–update training loop. |
| [DNAI-084 — Generalisation](../topics/DNAI-084-generalisation.md) | Explain transfer from training examples to new, unseen examples. |

No images, reader pages or Part 6 overview/recap were created in this pass. The Part overview and recap are scheduled for Pass 10, after DNAI-085–93 complete the Part.

## 2. Learning progression

- **DNAI-075 → DNAI-076:** The reader moves from evidence-informed decisions to the broad family of AI approaches that can support tasks.
- **DNAI-076 → DNAI-077:** The AI/ML map is followed by the practical task of framing a learning problem.
- **DNAI-077 → DNAI-078:** Once examples, labels and features are clear, supervised learning shows how labelled examples teach a model.
- **DNAI-078 → DNAI-079:** The reader contrasts learning with known target labels against discovering structure without supplied target labels.
- **DNAI-079 → DNAI-080:** The next contrast is learning through actions and feedback over time.
- **DNAI-080 → DNAI-081:** Having compared learning approaches, the reader examines how data is separated for model development and evaluation.
- **DNAI-081 → DNAI-082:** Data roles lead to the model, its adjustable parameters and the objective being optimised.
- **DNAI-082 → DNAI-083:** The model/loss mental model leads to the iterative training process.
- **DNAI-083 → DNAI-084:** Parameter updates may improve training fit; generalisation asks whether the learned pattern works on new examples.
- **DNAI-084 → DNAI-085:** Generalisation is the goal; overfitting, underfitting and regularisation explain common obstacles and responses.

## 3. Boundaries protected

- AI is broader than ML; ML is broader than deep learning. Rule-based AI remains a valid non-ML approach.
- DNAI-077 owns problem framing, examples, labels and features. It introduces but does not fully teach data leakage; DNAI-086 owns that topic.
- Supervised, unsupervised and reinforcement learning are distinct learning approaches. Clustering and dimensionality reduction are developed in DNAI-089; embeddings are developed in DNAI-091.
- Reinforcement-learning agents interact with an environment to learn a policy. This is not synonymous with agentic AI applications in Part 8.
- Training, validation and test data have separate roles. DNAI-067 sampling is about selecting observations from a population; DNAI-081 is about separating data for model development.
- DNAI-082 defines the model, parameters, loss and objective. DNAI-083 applies optimisation to update parameters. DNAI-064 remains the general mathematical foundation.
- Generalisation is transfer to unseen examples under intended conditions. DNAI-085 owns overfitting/underfitting and regularisation; DNAI-087 owns distribution shift and model drift; DNAI-092 owns evaluation metrics and calibration.
- Part 7's neural-network and sequence-model concepts remain later. DNAI-076 does not pre-teach neural-network internals.

## 4. Vision and quality review

The nine blueprints apply the project's governing principles:
- First-principles definitions before algorithm names or vendor terminology.
- One primary teaching responsibility per concept, with explicit prerequisites and adjacent-topic boundaries.
- Beginner-friendly examples chosen to clarify rather than create a forced recurring story.
- Important limitations retained: labels are imperfect, clusters need interpretation, reward is a proxy, test sets can be contaminated, loss is an objective proxy and test performance is not a guarantee.
- Visual briefs focus on one central mental model and avoid fixed panel grids, word quotas and decorative filler.
- Companion-page briefs reserve explanation and qualifications without duplicating the visual note.
- Part 5 → Part 6 and Part 6 → Part 7 hand-offs remain coherent.

## 5. Approval and production gates

1. DNAI-076–83 teaching texts and visual briefs are author-approved after the integrated Part 6 review; DNAI-084's prior individual approval is reaffirmed.
2. The Part 6 label `MACHINE LEARNING • DNAI-XXX` is author-confirmed and has been propagated to all DNAI-076–83 topic headers.
3. The integrated review is recorded in [PART_6_INTEGRATED_REVIEW_AND_APPROVAL_01.md](PART_6_INTEGRATED_REVIEW_AND_APPROVAL_01.md). The Part 6 overview and recap are now author-approved.
4. No images or reader pages were created in Pass 9. Topic-level editorial approval does not release image generation.
5. Book-wide visual production remains separately gated by VISUAL_PRODUCTION_PLAN.md.

## 6. Completion and next step

Pass 9 is complete and author-approved as part of the integrated DNAI-076–93 review. Continue with Pass 11 — Part 7A (DNAI-094–102), using [the integrated Part 6 approval record](PART_6_INTEGRATED_REVIEW_AND_APPROVAL_01.md) as the accepted hand-off.
