# DNAI-087 — Distribution Shift and Model Drift

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-087 — Distribution Shift and Model Drift
- **Part / position:** Part 6 — Machine learning; twelfth concept.
- **Required visual header label:** `MACHINE LEARNING • DNAI-087`.
- **Prerequisites:** DNAI-067 Sampling; DNAI-074 Forecasting and Time Series; DNAI-084 Generalisation.
- **Previous and next:** DNAI-086 → DNAI-087 → DNAI-088.

## 2. Teaching responsibility
- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** A model may generalise well on held-out data and still become less useful when the world, population or relationship it learned from changes. Readers need to understand why model quality must be reconsidered over time.
- **Central idea:** Distribution shift means the data encountered in use differs from the data used during development; model drift describes changes in model behaviour or performance over time, often associated with changing data or relationships.
- **Beginner-friendly explanation:** A model is developed using examples from particular conditions. In real use, those conditions may change. Customers, devices, products, behaviour, seasons or data-collection processes may differ from the development period. This is **distribution shift**: the distribution of incoming data, outcomes or the relationship between them has changed. Such changes can cause **model drift**—the model's predictions or performance no longer behave as expected. A change in input patterns may be visible before reliable outcome labels arrive; a change in the relationship between inputs and outcomes may only become clear when later outcomes are observed. Terminology varies across fields and organisations, so it is important to state what has changed rather than rely on a label alone.
- **Why it matters:** A model is not a permanent answer. Its usefulness depends on the population, environment, measurement process and time period in which it operates.
- **Example:** A delivery-delay model is trained before a major road network change. Routes, travel times and delivery patterns shift. The model still produces predictions, but its earlier performance may no longer describe current conditions. Monitoring changes and comparing predictions with later outcomes can reveal the degradation.
- **Limits / common confusion:** A change in input data does not automatically mean model performance has worsened; the change may be harmless or expected. A performance drop may also come from data quality, software changes or feedback processes rather than a changed real-world relationship. Retraining is not automatically the right response: first investigate what changed, whether the evidence is reliable and whether the intended task has changed.
- **What the reader should remember:** Model quality is conditional on the world it was trained to represent; monitor change, investigate its cause and reassess performance.

### Conceptual completeness check
- Explain distribution shift and model drift in plain language.
- Distinguish a change in incoming data from confirmed deterioration in outcomes.
- Explain why outcome labels may arrive later than input signals.
- Connect monitoring to investigation and reassessment.
- Recognise that retraining is a controlled response, not an automatic cure.

## 3. Boundaries and coherence
- **This page teaches:** Changing input/outcome conditions, possible model-performance deterioration, monitoring and reassessment.
- **It does not teach:** A full statistical taxonomy of shift, online-learning algorithms, retraining infrastructure or general data observability.
- **Earlier ideas:** DNAI-074 introduces changing patterns over time; DNAI-084 defines generalisation; DNAI-092 develops performance evaluation.
- **Later ideas:** DNAI-088 and DNAI-089 introduce task families; DNAI-093 covers deployment and ongoing model monitoring.
- **Related boundaries:** DNAI-054 monitors data-pipeline and product behaviour; DNAI-087 focuses on changes that may affect a model's usefulness. DNAI-084 concerns transfer to unseen examples under intended conditions; DNAI-087 concerns conditions changing. DNAI-093 owns production monitoring and response integration.
- **Sequence hand-off:** Before choosing a model family or interpreting its score, readers need to recognise what kind of prediction task it is solving. The next concept distinguishes classification from regression.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A model is trained against one set of conditions; the world changes; incoming examples or outcome relationships may no longer match what the model learned.
- **Main visual:** A simple before-and-after view: a development-period pattern and a later operating-period pattern, with the model's predictions becoming less aligned with observed outcomes. Separate an early input-signal change from later evidence of performance change.
- **Reading path:** Development conditions → model learned → new operating conditions → monitor signals/outcomes → investigate and reassess.
- **Essential labels:** DEVELOPMENT DATA; MODEL; NEW CONDITIONS; INPUT CHANGE; OUTCOME / PERFORMANCE; INVESTIGATE.
- **Takeaway:** A model must be reassessed when the conditions it was built for change.
- **Must show:** Input changes can be warning signs but do not alone prove performance deterioration; outcome evidence may arrive later.
- **Must not imply:** Every distribution change harms performance; every performance drop is concept drift; retraining always fixes the problem.
- **Omit:** Statistical distribution equations, drift-detection algorithms and monitoring-platform dashboards.
- **Density intention:** One before/after story with a clear distinction between a changed input pattern and confirmed model-performance change.

## 5. Companion reader page
Explain input/population change, changes in the relationship between inputs and outcomes, delayed labels, monitoring signals, investigation and retraining decisions. Note that exact drift terminology varies. Link DNAI-054, DNAI-067, DNAI-074, DNAI-084, DNAI-092 and DNAI-093.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-087`; image generation remains subject to the separate book-wide production gates.
