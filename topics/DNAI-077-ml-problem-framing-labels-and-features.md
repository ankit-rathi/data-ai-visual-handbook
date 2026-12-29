# DNAI-077 — ML Problem Framing, Labels and Features

## 1. Identity and place in the book
- **Part / position:** Part 6 — Machine Learning; second concept.
- **Slug:** ml-problem-framing-labels-and-features
- **Required visual header label:** `MACHINE LEARNING • DNAI-077`.
- **Prerequisites:** DNAI-058 Analytics; DNAI-059 Measurement, Metrics and KPIs; DNAI-067 Sampling; DNAI-076 Artificial Intelligence, Machine Learning and Deep Learning.
- **Previous and next:** DNAI-076 → DNAI-077 → DNAI-078.

## 2. Teaching responsibility
- **Teaching shape:** Process / foundational.
- **Why this concept needs its own page:** A learning algorithm cannot rescue a poorly framed question or unsuitable data. Readers need to understand what a model is being asked to learn and how examples are represented before comparing learning approaches.
- **Central idea:** ML problem framing translates a real-world goal into a learnable task by defining the prediction or behaviour of interest, the available examples, the target (when one exists), and the input features.
- **Beginner-friendly explanation:** Begin with the real-world question and the decision or action the result may support. Specify what one **example** represents (a customer, transaction, image or time period), what outcome is relevant, and when the prediction must be made. In supervised learning, the desired outcome for each example is recorded as a **label**—the answer the model is trained to predict. **Features** are the input attributes used by the model to make that prediction. For example, a delivery-delay model might use route distance, weather known at dispatch and parcel characteristics to predict whether a parcel will arrive late. The label is the later observed delivery outcome. Features must be available at the intended prediction time; using information that only becomes known afterwards creates leakage. Some learning tasks have no explicit label, so the framing must match the approach.
- **Why it matters:** Clear framing determines what data is needed, what success means, which methods are appropriate and whether the model can be used safely in a real workflow.
- **Example:** A bank asks whether a transaction should be flagged for review. It defines a transaction as one example, later-confirmed fraud status as the label, and only information available when the transaction is assessed as candidate features. It also decides what happens after a flag and what errors cost.
- **Limits / common confusion:** A label is an operational definition, not necessarily ground truth; labels can be delayed, incomplete or biased. A feature is not automatically a cause. A model trained to predict an outcome does not decide what action should follow. Problem framing must consider who is affected, the prediction time, intended use and error consequences.
- **Remember:** Define the real task first; then define examples, labels and features that are valid for that task and time.

### Conceptual completeness check
- Define the unit/example and the target question.
- Distinguish label (target) from feature (input).
- Explain prediction-time availability and leakage risk.
- Connect task definition to evaluation and downstream decisions.
- Recognise that some ML tasks do not use labels.

## 3. Boundaries and coherence
- **This page teaches:** Turning a real task into an ML problem; examples, targets/labels, features, prediction time and intended use.
- **It does not teach:** Detailed feature engineering, feature selection algorithms, model families, evaluation metrics or data-leakage treatment in full.
- **Earlier ideas:** Analytics questions, measurement, sampling and the AI/ML map.
- **Later ideas:** DNAI-078–80 describe learning approaches; DNAI-081 covers data splits; DNAI-086 treats leakage in more detail.
- **Related boundaries:** DNAI-059 defines metrics/KPIs for measuring outcomes; DNAI-092 covers model evaluation and calibration. DNAI-086 explains leakage across ML development. This page gives only the framing-level warning that future information cannot be used as a valid input.
- **Sequence hand-off:** Once a task, examples and target are clear, the reader can compare how different learning approaches use examples and feedback.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A row of real-world examples becomes a learning table: features are the inputs; label is the target to learn.
- **Main visual:** A simple delivery example with three parcels. Show only dispatch-time facts as feature columns and a separate later outcome column labelled TARGET / LABEL. Place a visible time boundary between prediction time and later outcome.
- **Reading path:** Real-world goal → example/unit → features available now → label/outcome to learn → intended prediction/use.
- **Essential labels:** TASK; EXAMPLE; FEATURES (INPUTS); LABEL (TARGET); PREDICTION TIME.
- **Takeaway:** A model can only learn a useful task when its examples, inputs and target are clearly defined.
- **Must show:** Features are inputs, label is the target in supervised learning, and future information is unavailable at prediction time.
- **Must not imply:** All ML uses labels, labels are always correct, or features explain causes.
- **Omit:** Feature-engineering catalogues, code, model diagrams and performance scores.
- **Density:** One small tabular example and one clear time boundary; prioritise feature/label distinction.

## 5. Companion reader page
Explain target definition, unit of analysis, prediction horizon, feature availability, intended users and downstream actions. Discuss label delay, proxy labels and label quality briefly. Link DNAI-059, DNAI-067, DNAI-078, DNAI-081, DNAI-086 and DNAI-092.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-077`; image generation remains subject to the separate book-wide production gates.
