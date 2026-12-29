# DNAI-081 — Training, Validation and Test Data

## 1. Identity and place in the book
- **Part / position:** Part 6 — Machine Learning; sixth concept.
- **Slug:** training-validation-and-test-data
- **Required visual header label:** `MACHINE LEARNING • DNAI-081`.
- **Prerequisites:** DNAI-067 Sampling; DNAI-076 Artificial Intelligence, Machine Learning and Deep Learning; DNAI-077 ML Problem Framing, Labels and Features; DNAI-078 Supervised Learning.
- **Previous and next:** DNAI-080 → DNAI-081 → DNAI-082.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / process.
- **Why this concept needs its own page:** Model performance can look impressive when measured on examples used to fit or repeatedly tune the model. Readers need to understand data separation before they can interpret credible evidence about performance on new cases.
- **Central idea:** Training, validation and test sets serve different roles: fitting model parameters, guiding development choices, and providing a final estimate of performance on held-out data.
- **Beginner-friendly explanation:** A dataset is often divided into separate subsets before model development. The **training set** is used by the learning procedure to fit model parameters. The **validation set** helps compare model choices, tune settings and make development decisions. The **test set** is held aside until the model and major choices are settled, then used to estimate how well the final selected approach performs on unseen data. The test set is not a magic guarantee: it must represent the intended use, remain separate from development decisions and be interpreted with uncertainty.
- **Why it matters:** Separating these roles reduces the risk of mistaking performance on familiar examples for performance on new cases.
- **Example:** A team develops a model to estimate delivery delays. It fits candidate models on historical training examples, compares choices using validation data, then evaluates the selected model once on a later held-out test period to estimate performance on future deliveries.
- **Limits / common confusion:** Repeatedly checking the test set and changing the model based on its results turns it into part of development and weakens its independence. Random splitting may be inappropriate for time-ordered data, grouped entities or highly imbalanced classes. Data leakage can contaminate any split if information crosses boundaries or features include future knowledge.
- **Remember:** Training fits; validation guides; test estimates final performance—provided the separation and evaluation design are respected.

### Conceptual completeness check
- Explain the distinct purpose of each split.
- Understand why the test set should not guide repeated model tuning.
- Recognise time, group and class-balance constraints on splitting.
- Connect data separation to generalisation and evaluation.
- Avoid claiming that a held-out test score guarantees future performance.

## 3. Boundaries and coherence
- **This page teaches:** The roles of training, validation and test data and the principle of held-out evaluation.
- **It does not teach:** Detailed cross-validation, temporal validation protocols, leakage taxonomy or evaluation metrics.
- **Earlier ideas:** Sampling, problem framing and supervised learning.
- **Later ideas:** DNAI-082 describes model parameters and loss; DNAI-084 introduces generalisation; DNAI-086 treats leakage in detail; DNAI-092 covers evaluation and calibration.
- **Related boundaries:** DNAI-067 covers sampling from a population; this page covers splitting a dataset for model development. DNAI-086 explains how invalid information can cross the development/evaluation boundary. DNAI-092 owns performance metrics and calibration.
- **Sequence hand-off:** With the data roles established, the reader can understand what a model contains and what learning tries to improve.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** One dataset is separated into three non-interchangeable roles: train, validate, test.
- **Main visual:** A simple timeline of historical delivery examples partitioned into training and validation, followed by a later held-out test period. Use three distinct containers and arrows labelled FIT, CHOOSE, FINAL CHECK.
- **Reading path:** Available examples → training (fit) → validation (compare/tune) → test (final estimate).
- **Essential labels:** TRAINING; VALIDATION; TEST; FIT; DEVELOP/SELECT; FINAL EVALUATION.
- **Takeaway:** Keep the final test data out of model development if it is to provide an honest final check.
- **Must show:** Separate roles and the held-out nature of the test set.
- **Must not imply:** A fixed percentage split is universally correct or random splitting is always appropriate.
- **Omit:** Cross-validation diagrams, leakage taxonomy, metric catalogues and code.
- **Density:** One three-stage separation visual; a small warning about time-aware splitting.

## 5. Companion reader page
Explain why splits are needed, how the split strategy depends on time, groups and data volume, and why repeated test-set tuning undermines independence. Introduce cross-validation only as an alternative development technique, without making it the page's centre. Link DNAI-067, DNAI-077, DNAI-084, DNAI-086 and DNAI-092.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-081`; image generation remains subject to the separate book-wide production gates.
