# DNAI-082 — Models, Parameters, Loss and Objectives

## 1. Identity and place in the book
- **Part / position:** Part 6 — Machine Learning; seventh concept.
- **Slug:** models-parameters-loss-and-objectives
- **Required visual header label:** `MACHINE LEARNING • DNAI-082`.
- **Prerequisites:** DNAI-061 Mathematical Thinking, Algebra and Notation; DNAI-062 Functions, Graphs and Change; DNAI-076 Artificial Intelligence, Machine Learning and Deep Learning; DNAI-077 ML Problem Framing, Labels and Features; DNAI-078 Supervised Learning.
- **Previous and next:** DNAI-081 → DNAI-082 → DNAI-083.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** Before understanding training, readers need a mental model of what a model is, what its parameters represent and how a loss function expresses the mismatch that learning attempts to reduce.
- **Central idea:** An ML model is a parameterised function that maps inputs to outputs; a loss function measures prediction error or another undesired outcome so a learning procedure can adjust parameters.
- **Beginner-friendly explanation:** Think of a model as a rule-shaped mathematical function whose behaviour depends on adjustable values called **parameters**. It receives features and produces an output, such as a predicted price. During supervised training, the prediction can be compared with the known target using a **loss function**, which assigns a numerical penalty to the mismatch. A learning procedure then seeks parameter values that reduce the loss over training examples. The **objective** is the quantity the procedure is set up to optimise; it may include more than a simple prediction loss, such as regularisation or other constraints. The chosen loss and objective influence what the model learns to prioritise.
- **Why it matters:** This provides the conceptual bridge between a model's predictions and the training process that changes its parameters.
- **Example:** A simple house-price model combines features such as floor area and age with adjustable weights to produce a predicted price. A loss function compares the prediction with the observed sale price. Training changes the weights to reduce the measured error across examples.
- **Limits / common confusion:** A lower training loss does not guarantee better performance on new data or a better real-world outcome. The loss is a mathematical proxy; it may not capture every cost, fairness concern or practical objective. Parameters are not necessarily human-interpretable. A model is not the same as the full application or decision process using it.
- **Remember:** The model maps inputs to outputs; parameters shape its behaviour; the loss/objective tells learning what to improve.

### Conceptual completeness check
- Explain model as input-to-output mapping.
- Distinguish features, predictions, parameters, targets and loss.
- Understand that training adjusts parameters in relation to an objective.
- Recognise that the objective is a chosen proxy, not the whole human goal.
- Connect this concept to gradient-based training without teaching it early.

## 3. Boundaries and coherence
- **This page teaches:** The model/parameter/loss/objective mental model.
- **It does not teach:** Detailed architectures, specific loss formulas, gradient descent mechanics, backpropagation or model evaluation metrics.
- **Earlier ideas:** Functions, variables, supervised learning and data splits.
- **Later ideas:** DNAI-083 explains how parameters are updated; DNAI-084 explains whether learned patterns transfer to unseen examples.
- **Related boundaries:** DNAI-064 teaches gradients and optimisation intuitively; DNAI-083 applies optimisation to model training. DNAI-092 owns evaluation metrics and calibration. DNAI-088 distinguishes classification and regression task outputs.
- **Sequence hand-off:** With the model and objective understood, the next page explains how training uses data and optimisation to adjust model parameters.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Inputs flow through a model whose adjustable parameters shape a prediction; a loss compares prediction with target.
- **Main visual:** House-price example: feature inputs → simple model with adjustable weights → predicted price; compare prediction with known sale price → loss signal.
- **Reading path:** FEATURES → MODEL + PARAMETERS → PREDICTION → COMPARE WITH TARGET → LOSS.
- **Essential labels:** INPUT FEATURES; MODEL; PARAMETERS; PREDICTION; TARGET; LOSS.
- **Takeaway:** Learning changes model parameters to improve a defined objective.
- **Must show:** Prediction and target are compared; parameters shape model behaviour.
- **Must not imply:** Loss is the whole real-world goal or a low training loss proves a useful model.
- **Omit:** Formula-heavy loss definitions, neural-network internals and optimizer names.
- **Density:** One compact input-model-output comparison with one loss feedback arrow.

## 5. Companion reader page
Explain model as a parameterised function, use a simple linear model as intuition without requiring algebraic derivation, compare prediction to target, and explain loss versus broader objective. Link DNAI-062, DNAI-064, DNAI-078, DNAI-083, DNAI-084 and DNAI-092.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-082`; image generation remains subject to the separate book-wide production gates.
