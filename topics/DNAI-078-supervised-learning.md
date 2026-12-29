# DNAI-078 — Supervised Learning

## 1. Identity and place in the book
- **Part / position:** Part 6 — Machine Learning; third concept.
- **Slug:** supervised-learning
- **Required visual header label:** `MACHINE LEARNING • DNAI-078`.
- **Prerequisites:** DNAI-076 Artificial Intelligence, Machine Learning and Deep Learning; DNAI-077 ML Problem Framing, Labels and Features.
- **Previous and next:** DNAI-077 → DNAI-078 → DNAI-079.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / process.
- **Why this concept needs its own page:** Supervised learning is a central ML approach and provides the basic mental model of learning from examples paired with known target outcomes.
- **Central idea:** Supervised learning trains a model using examples that include input features and corresponding target labels, so it can predict targets for new examples.
- **Beginner-friendly explanation:** Imagine teaching with worked examples. Each training example contains input information and a known answer. A learning procedure adjusts a model so its predictions fit those examples according to a chosen objective. After training, the model receives features for a new example and produces a prediction. In **classification**, the target is a category, such as fraud / not fraud. In **regression**, the target is a numerical quantity, such as expected delivery time. The model does not simply memorise a table of answers; useful learning means it can perform on examples it has not seen during training.
- **Why it matters:** Many practical tasks—spam detection, demand estimation, image categorisation and risk scoring—can be framed as predicting a known outcome from available information.
- **Example:** A model is trained on historical house records with features such as size, location and age, paired with sale prices. It learns a relationship that can estimate a price for a new house. The predicted price is an estimate, not a guaranteed sale price.
- **Limits / common confusion:** Training examples need reliable and relevant labels. Historical patterns may not continue. A high score on training examples does not prove performance on new cases. Predictions can reflect sampling, measurement or historical biases. Classification and regression describe target types, not a guarantee of model quality.
- **Remember:** Supervised learning learns a mapping from examples with known targets to predictions for new examples.

### Conceptual completeness check
- Explain the paired input/target training example.
- Distinguish classification from regression by target type.
- Explain training versus prediction on a new example.
- Connect performance on unseen data to generalisation.
- Recognise label quality, bias and changing conditions.

## 3. Boundaries and coherence
- **This page teaches:** Learning from labelled examples; the basic training-to-prediction pattern; classification and regression as supervised task forms.
- **It does not teach:** Specific algorithms, detailed model fitting, metrics, calibration, validation procedures or causal inference.
- **Earlier ideas:** ML problem framing, features and labels.
- **Later ideas:** DNAI-079 and DNAI-080 introduce other learning approaches; DNAI-081–84 explain data separation, model/loss, training and generalisation.
- **Related boundaries:** DNAI-088 later develops classification and regression as task types and compares their outputs and evaluation. This page only uses them to illustrate supervised targets; do not pre-teach their detailed treatment. DNAI-082–83 explain models and training mechanics.
- **Sequence hand-off:** Having seen learning from labelled examples, readers next examine learning when the data has no supplied target labels.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Examples with inputs plus known answers teach a model to predict an answer for a new input.
- **Main visual:** A simple set of labelled fruit examples (features: colour and weight; label: fruit type) flows into a model, then a new unlabelled fruit enters and receives a predicted category. Keep labels illustrative and avoid implying the model uses only two features in real systems.
- **Reading path:** Labelled examples → learning/model → new input → predicted label.
- **Essential labels:** INPUT FEATURES; KNOWN LABEL; TRAINING EXAMPLES; MODEL; NEW EXAMPLE; PREDICTION.
- **Takeaway:** Supervised learning learns from examples that include the answer it is being taught to predict.
- **Must show:** Training examples have known target labels; new examples do not.
- **Must not imply:** A model learns perfectly, labels are unquestionable truth, or it can only make categorical predictions.
- **Omit:** Algorithm names, equations and scoreboards.
- **Density:** One simple train-to-predict flow with a small set of labelled examples.

## 5. Companion reader page
Explain the training/prediction distinction, classification and regression targets, label quality and why unseen examples matter. Mention that the model learns statistical patterns rather than a guaranteed causal explanation. Link DNAI-077, DNAI-081–84 and DNAI-088.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-078`; image generation remains subject to the separate book-wide production gates.
