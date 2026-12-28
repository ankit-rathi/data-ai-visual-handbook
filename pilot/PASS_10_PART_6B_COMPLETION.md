# Pass 10 — Part 6B: Reliable Machine Learning

**Date:** 28 December 2026  
**Status:** Editorial drafts prepared; author review pending. Pass 9 remains open for the separate review of FND-76–83.  
**Scope:** FND-85–93, plus draft Part 6 overview and recap.  
**Architecture:** Canonical order and IDs preserved.  
**Series label:** Author-confirmed as `MACHINE LEARNING • FND-XX`.

## 1. Deliverables

| Topic | Primary teaching responsibility |
|---|---|
| [FND-85 — Overfitting, Underfitting and Regularisation](../topics/FND-85-overfitting-underfitting-and-regularisation.md) | Explain common fitting failures and how regularisation discourages unnecessary complexity without guaranteeing generalisation. |
| [FND-86 — Data Leakage](../topics/FND-86-data-leakage.md) | Show how future, target or improperly held-out information can make model evaluation misleading. |
| [FND-87 — Distribution Shift and Model Drift](../topics/FND-87-distribution-shift-and-model-drift.md) | Explain changing operating conditions, possible model-performance deterioration and the need to investigate before responding. |
| [FND-88 — Classification and Regression](../topics/FND-88-classification-and-regression.md) | Distinguish predicting categories from estimating numerical quantities. |
| [FND-89 — Clustering and Dimensionality Reduction](../topics/FND-89-clustering-and-dimensionality-reduction.md) | Explain grouping by similarity and representing data with fewer dimensions as distinct goals. |
| [FND-90 — Decision Trees and Ensemble Methods](../topics/FND-90-decision-trees-and-ensemble-methods.md) | Explain feature-based tree decisions and the idea of combining models through bagging and boosting. |
| [FND-91 — Vectors and Embeddings](../topics/FND-91-vectors-and-embeddings.md) | Connect mathematical vectors to learned representations that encode task-relevant relationships. |
| [FND-92 — Model Evaluation and Calibration](../topics/FND-92-model-evaluation-and-calibration.md) | Connect task-aligned performance measures with the reliability of predicted probabilities. |
| [FND-93 — Model Deployment and Monitoring](../topics/FND-93-model-deployment-and-monitoring.md) | Explain production use, service versus model monitoring, feedback and controlled updates. |

Part-level reader drafts:
- [Part 6 overview](../parts/part-06-overview.md) — draft.
- [Part 6 recap](../parts/part-06-recap.md) — draft, to be reviewed after the concept sequence is accepted.

No concept images or published concept reader pages were created in this pass.

## 2. Learning progression

- **FND-84 → FND-85:** Generalisation is the goal; underfitting and overfitting explain common ways to miss it, while regularisation may help manage model complexity.
- **FND-85 → FND-86:** Even a model with an appropriate fit can appear successful for the wrong reason if information leaks into training or evaluation.
- **FND-86 → FND-87:** Leakage can invalidate development evidence; distribution shift explains why a valid model may later face changed conditions.
- **FND-87 → FND-88:** Readers move from changing operating conditions to the kinds of target a model is designed to predict.
- **FND-88 → FND-89:** After supervised prediction tasks, readers explore unsupervised structure through grouping and lower-dimensional representations.
- **FND-89 → FND-90:** Data patterns and representations lead to a model family that builds predictions through feature-based splits and model combinations.
- **FND-90 → FND-91:** Model families are followed by learned representations that express items as vectors.
- **FND-91 → FND-92:** Representations are useful only when tested against the intended task; evaluation and calibration assess different aspects of model behaviour.
- **FND-92 → FND-93:** Offline evidence leads to release into a real workflow and ongoing monitoring.
- **FND-93 → FND-94:** Predictive models can now be framed, trained, evaluated and operated; Part 7 begins to explain neural networks and sequence models.

## 3. Boundaries protected

- **FND-84 versus FND-85:** Generalisation is transfer to unseen examples; FND-85 explains underfitting, overfitting and regularisation as common fitting problems.
- **FND-85 versus FND-86:** Overfitting is excessive adaptation to training examples; leakage is invalid information entering inputs or development/evaluation. They can coexist but are not the same problem.
- **FND-86 versus FND-81/FND-77:** FND-77 defines prediction-time information; FND-81 defines data-split roles; FND-86 explains how invalid information or contamination undermines them.
- **FND-87 versus FND-54:** FND-54 monitors operational data flows and products; FND-87 concerns changes that may affect model behaviour and performance.
- **FND-87 versus FND-93:** FND-87 explains the phenomenon and why reassessment is needed; FND-93 connects monitoring and response to a deployed predictive model.
- **FND-88 versus FND-78:** FND-78 explains supervised learning from labelled examples; FND-88 distinguishes two common target/output types.
- **FND-89 versus FND-91:** FND-89 covers clustering and dimensionality reduction; FND-91 covers learned vector representations. Embeddings are not synonymous with dimensionality reduction or vector search.
- **FND-90 versus FND-94:** FND-90 introduces decision trees and ensembles; neural-network architecture belongs in Part 7.
- **FND-91 versus FND-105/106:** FND-91 explains the representation; later Part 7 topics explain retrieval and vector-search mechanisms that may use it.
- **FND-92 versus FND-75/FND-73:** FND-92 evaluates predictive model behaviour; FND-75 is decision analysis and FND-73 is statistical bias/confounding. Societal fairness is treated in Part 9.
- **FND-93 versus FND-43/FND-111:** FND-43 covers general data-system operations; FND-93 covers predictive-model serving and monitoring; FND-111 covers additional generative-AI lifecycle responsibilities.

## 4. Part 6 synthesis

The overview and recap drafts treat Part 6 as an end-to-end learning journey: frame a task, prepare valid examples, choose a learning approach, train and assess a model, understand failure modes, select suitable evaluation, deploy and monitor. They avoid turning the Part into a catalogue of algorithms or repeating the Part 7 neural-network lessons.

The Part 6 overview/recap remain drafts because Part 9's FND-76–83 sequence has not yet received its author checkpoint. Reconcile both Part 6 drafts after the upstream and current concept batches are reviewed.

## 5. Vision, accuracy and framework integration

- First-principles explanations, one primary teaching responsibility, explicit boundaries and concept-led visual direction have been maintained.
- The confirmed Part 6 series label has been propagated to FND-76–83; this corrects stale “label unconfirmed” statements without changing their draft or approval status.
- The visual-note RCA from the three uploaded evaluation images is recorded in [VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md](VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). Its minimal semantic-fidelity control has been added to the Project Bible, reusable prompt and Visual Production Plan.
- Deferred image rework for FND-54 and FND-64, optional FND-44 refinement, and shared-identity comparison remain tracked separately. Image generation availability does not block Pass 10 or later editorial work.

## 6. Review and approval status

- FND-85–93 teaching text: Draft; author review pending.
- FND-85–93 visual briefs: Draft; author review pending.
- Part 6 overview and recap: Draft; author review pending.
- Images: Not generated.
- Published reader pages: Not created.
- Part 6 as a whole: Not yet editorially closed.

**Upstream dependency note:** Pass 9 still awaits author review of FND-76–83. FND-84 is individually author-approved, but that does not approve the complete Pass 9 batch. Pass 10 has been prepared against the current Pass 9 drafts at the author's instruction; final Part 6 integration and closure must reconcile any changes made when Pass 9 is reviewed.

## 7. Next step

Review Pass 9 and Pass 10 as one connected Part 6 learning sequence, while keeping their author-approval records distinct. Resolve any cross-batch feedback, then approve the Part 6 overview and recap only after the complete sequence is coherent. VCA-04 remains scheduled after Pass 12; it will review Parts 1–7 cumulatively.
