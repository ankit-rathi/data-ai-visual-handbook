# DNAI-084 — Generalisation

## 1. Identity and place in the book
- **Part / position:** Part 6 — Machine Learning; ninth concept.
- **Slug:** generalisation
- **Required visual header label:** `MACHINE LEARNING • DNAI-084`.
- **Prerequisites:** DNAI-078 Supervised Learning; DNAI-081 Training, Validation and Test Data; DNAI-082 Models, Parameters, Loss and Objectives; DNAI-083 Model Training and Optimisation.
- **Previous and next:** DNAI-083 → DNAI-084 → DNAI-085.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** The purpose of learning is not to perform well only on examples already seen. Generalisation is the central test of whether a model has learned patterns that remain useful on new examples from the intended setting.
- **Central idea:** Generalisation is a model's ability to perform usefully on new, unseen examples drawn from the conditions in which it is intended to operate.
- **Beginner-friendly explanation:** A model is trained on a finite collection of examples, but it is usually meant to make predictions for cases it has not encountered before. **Generalisation** describes how well its learned patterns transfer to those new cases. A model that simply memorises training examples may achieve very low training error but perform poorly on new data. The difference between performance on training data and performance on separate unseen data is often called a **generalisation gap**. A validation or test set can provide evidence about this transfer, provided it is kept appropriately separate and resembles the intended use. Generalisation is always relative to a target population or operating environment; performance can change when that environment changes.
- **Why it matters:** A model that cannot generalise may look successful during development but fail when used with real customers, transactions, images or future events.
- **Example:** A model recognises photos of dogs from a training collection. If all training photos show dogs outdoors and all non-dog examples are indoors, it may learn background clues instead of useful animal features. It can score highly on familiar examples but fail on new photos with different backgrounds.
- **Limits / common confusion:** A good test score is an estimate, not a guarantee. It depends on the test data, sample size, evaluation design and similarity to future conditions. Generalisation does not mean a model works for every population or context. Distribution shift and drift are treated separately in DNAI-087.
- **Remember:** The real test of learning is performance on new examples—not merely success on the examples used to train the model.

### Conceptual completeness check
- Distinguish memorising training examples from learning transferable patterns.
- Explain unseen data and the generalisation gap.
- Connect validation/test evaluation to evidence about generalisation.
- Recognise that generalisation is relative to an intended population and setting.
- Distinguish ordinary generalisation from performance after distribution shift.

## 3. Boundaries and coherence
- **This page teaches:** Transfer from training examples to unseen examples and why held-out evaluation matters.
- **It does not teach:** The full taxonomy of overfitting/underfitting, regularisation techniques, distribution shift, drift or evaluation metrics.
- **Earlier ideas:** Supervised learning, data splits, models/loss and training.
- **Later ideas:** DNAI-085 explains overfitting, underfitting and regularisation; DNAI-087 explains distribution shift and model drift; DNAI-092 explains model evaluation and calibration.
- **Related boundaries:** DNAI-085 owns causes and responses to overfitting/underfitting. DNAI-087 concerns changed data conditions after or around deployment. DNAI-092 owns metrics for evaluating predictive performance. This page establishes the core concept of transfer to unseen examples.
- **Sequence hand-off:** Generalisation is the goal; the next page examines why models may fail to achieve it and how regularisation can help.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A model learns from one set of examples and is then challenged with new examples; the gap between performance on familiar and unseen data matters.
- **Main visual:** Two side-by-side groups of examples: familiar training cases and new unseen cases. Show a model performing well on training examples but with a visible mismatch on new cases in a memorisation scenario; optionally contrast with a simpler model whose pattern transfers better.
- **Reading path:** Training examples → learned pattern → unseen examples → compare performance → generalisation evidence.
- **Essential labels:** TRAINING EXAMPLES; LEARNED PATTERN; UNSEEN EXAMPLES; PERFORMANCE; GENERALISATION GAP.
- **Takeaway:** Learning is useful when patterns transfer to new examples from the intended setting.
- **Must show:** Performance on unseen examples, not just training examples.
- **Must not imply:** A test score guarantees future success or generalisation across every population and environment.
- **Omit:** Regularisation methods, evaluation metric catalogue and distribution-shift diagrams.
- **Density:** A simple familiar-versus-new comparison; keep the model behaviour visible rather than adding equations.

## 5. Companion reader page
Explain why training performance alone is insufficient, how held-out evaluation estimates transfer, what a generalisation gap indicates and why evaluation data must reflect intended use. Link DNAI-081, DNAI-085, DNAI-087 and DNAI-092.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed in VCA-03; no architecture change proposed
- Visual brief: Author-approved; Part 6 label `MACHINE LEARNING • DNAI-084` is author-confirmed
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026; reaffirmed in integrated Part 6 review on 28 December 2026

## 7. Production record
DNAI-084 was individually author-approved on 27 December 2026 and reaffirmed in the integrated Part 6 review on 28 December 2026. Pass 9 is now author-approved as part of the integrated DNAI-076–93 review. The author-confirmed Part 6 label is `MACHINE LEARNING • DNAI-084`; DNAI-084 is authorised for evaluation-only image generation. This does not release book-wide production.
