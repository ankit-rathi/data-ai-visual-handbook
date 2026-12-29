# Pass 10 — Part 6B: Reliable Machine Learning

**Date:** 28 December 2026  
**Status:** Author-approved on 28 December 2026 after integrated review with Pass 9.  
**Scope:** DNAI-085–93, plus the Part 6 overview and recap (both author-approved after integrated review).  
**Architecture:** Canonical order and IDs preserved.  
**Series label:** Author-confirmed as `MACHINE LEARNING • DNAI-XXX`.

## 1. Deliverables

| Topic | Primary teaching responsibility |
|---|---|
| [DNAI-085 — Overfitting, Underfitting and Regularisation](../topics/DNAI-085-overfitting-underfitting-and-regularisation.md) | Explain common fitting failures and how regularisation discourages unnecessary complexity without guaranteeing generalisation. |
| [DNAI-086 — Data Leakage](../topics/DNAI-086-data-leakage.md) | Show how future, target or improperly held-out information can make model evaluation misleading. |
| [DNAI-087 — Distribution Shift and Model Drift](../topics/DNAI-087-distribution-shift-and-model-drift.md) | Explain changing operating conditions, possible model-performance deterioration and the need to investigate before responding. |
| [DNAI-088 — Classification and Regression](../topics/DNAI-088-classification-and-regression.md) | Distinguish predicting categories from estimating numerical quantities. |
| [DNAI-089 — Clustering and Dimensionality Reduction](../topics/DNAI-089-clustering-and-dimensionality-reduction.md) | Explain grouping by similarity and representing data with fewer dimensions as distinct goals. |
| [DNAI-090 — Decision Trees and Ensemble Methods](../topics/DNAI-090-decision-trees-and-ensemble-methods.md) | Explain feature-based tree decisions and the idea of combining models through bagging and boosting. |
| [DNAI-091 — Vectors and Embeddings](../topics/DNAI-091-vectors-and-embeddings.md) | Connect mathematical vectors to learned representations that encode task-relevant relationships. |
| [DNAI-092 — Model Evaluation and Calibration](../topics/DNAI-092-model-evaluation-and-calibration.md) | Connect task-aligned performance measures with the reliability of predicted probabilities. |
| [DNAI-093 — Model Deployment and Monitoring](../topics/DNAI-093-model-deployment-and-monitoring.md) | Explain production use, service versus model monitoring, feedback and controlled updates. |

Part-level reader pages:
- [Part 6 overview](../parts/part-06-overview.md) — author-approved 28 December 2026.
- [Part 6 recap](../parts/part-06-recap.md) — author-approved 28 December 2026.

No concept images or published concept reader pages were created in this pass.

## 2. Learning progression

- **DNAI-084 → DNAI-085:** Generalisation is the goal; underfitting and overfitting explain common ways to miss it, while regularisation may help manage model complexity.
- **DNAI-085 → DNAI-086:** Even a model with an appropriate fit can appear successful for the wrong reason if information leaks into training or evaluation.
- **DNAI-086 → DNAI-087:** Leakage can invalidate development evidence; distribution shift explains why a valid model may later face changed conditions.
- **DNAI-087 → DNAI-088:** Readers move from changing operating conditions to the kinds of target a model is designed to predict.
- **DNAI-088 → DNAI-089:** After supervised prediction tasks, readers explore unsupervised structure through grouping and lower-dimensional representations.
- **DNAI-089 → DNAI-090:** Data patterns and representations lead to a model family that builds predictions through feature-based splits and model combinations.
- **DNAI-090 → DNAI-091:** Model families are followed by learned representations that express items as vectors.
- **DNAI-091 → DNAI-092:** Representations are useful only when tested against the intended task; evaluation and calibration assess different aspects of model behaviour.
- **DNAI-092 → DNAI-093:** Offline evidence leads to release into a real workflow and ongoing monitoring.
- **DNAI-093 → DNAI-094:** Predictive models can now be framed, trained, evaluated and operated; Part 7 begins to explain neural networks and sequence models.

## 3. Boundaries protected

- **DNAI-084 versus DNAI-085:** Generalisation is transfer to unseen examples; DNAI-085 explains underfitting, overfitting and regularisation as common fitting problems.
- **DNAI-085 versus DNAI-086:** Overfitting is excessive adaptation to training examples; leakage is invalid information entering inputs or development/evaluation. They can coexist but are not the same problem.
- **DNAI-086 versus DNAI-081/DNAI-077:** DNAI-077 defines prediction-time information; DNAI-081 defines data-split roles; DNAI-086 explains how invalid information or contamination undermines them.
- **DNAI-087 versus DNAI-054:** DNAI-054 monitors operational data flows and products; DNAI-087 concerns changes that may affect model behaviour and performance.
- **DNAI-087 versus DNAI-093:** DNAI-087 explains the phenomenon and why reassessment is needed; DNAI-093 connects monitoring and response to a deployed predictive model.
- **DNAI-088 versus DNAI-078:** DNAI-078 explains supervised learning from labelled examples; DNAI-088 distinguishes two common target/output types.
- **DNAI-089 versus DNAI-091:** DNAI-089 covers clustering and dimensionality reduction; DNAI-091 covers learned vector representations. Embeddings are not synonymous with dimensionality reduction or vector search.
- **DNAI-090 versus DNAI-094:** DNAI-090 introduces decision trees and ensembles; neural-network architecture belongs in Part 7.
- **DNAI-091 versus DNAI-105/106:** DNAI-091 explains the representation; later Part 7 topics explain retrieval and vector-search mechanisms that may use it.
- **DNAI-092 versus DNAI-075/DNAI-073:** DNAI-092 evaluates predictive model behaviour; DNAI-075 is decision analysis and DNAI-073 is statistical bias/confounding. Societal fairness is treated in Part 9.
- **DNAI-093 versus DNAI-043/DNAI-111:** DNAI-043 covers general data-system operations; DNAI-093 covers predictive-model serving and monitoring; DNAI-111 covers additional generative-AI lifecycle responsibilities.

## 4. Part 6 synthesis

The Part 6 overview and recap treat the Part as an end-to-end learning journey: frame a task, prepare valid examples, choose a learning approach, train and assess a model, understand failure modes, select suitable evaluation, deploy and monitor. They avoid turning the Part into a catalogue of algorithms or repeating the Part 7 neural-network lessons. Both pages were reviewed against the complete DNAI-076–93 sequence and author-approved on 28 December 2026.

## 5. Vision, accuracy and framework integration

- First-principles explanations, one primary teaching responsibility, explicit boundaries and concept-led visual direction have been maintained.
- The confirmed Part 6 series label has been propagated to DNAI-076–83; all DNAI-076–93 topic headers now use the canonical label and their teaching texts/visual briefs are author-approved.
- The visual-note RCA from the three uploaded evaluation images is recorded in [VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md](VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). Its minimal semantic-fidelity control has been added to the Project Bible, reusable prompt and Visual Production Plan.
- Deferred image rework for DNAI-054 and DNAI-064, optional DNAI-044 refinement, and shared-identity comparison remain tracked separately. Image generation availability does not block Pass 10 or later editorial work.

## 6. Review and approval status

- DNAI-085–93 teaching text: Author-approved.
- DNAI-085–93 visual briefs: Author-approved.
- Part 6 overview and recap: Author-approved.
- Images for DNAI-076–93: Not generated in Passes 9–10.
- Published reader pages for DNAI-076–93: Not created.
- Part 6 editorial sequence: Complete and author-approved; the visual-production release remains separate.

**Integrated review note:** Passes 9 and 10 were reviewed together as DNAI-076–93. Both are author-approved, with DNAI-084's prior individual approval reaffirmed. Three clarifications were made: DNAI-083 distinguishes the gradient from the parameter-update direction when minimising loss; DNAI-089 notes that dimensionality reduction is not always unsupervised; and DNAI-092 distinguishes repeated validation evidence from a final held-out test estimate. See [the integrated Part 6 review and approval record](PART_6_INTEGRATED_REVIEW_AND_APPROVAL_01.md).

## 7. Next step

Pass 10 is complete and author-approved together with Pass 9. Proceed to [Pass 11 — Part 7A (DNAI-094–102)](PASS_11_PART_7A_COMPLETION.md). VCA-04 remains scheduled after Pass 12 and will review Parts 1–7 cumulatively.
