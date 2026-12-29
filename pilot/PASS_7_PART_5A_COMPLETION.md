# Pass 7 — Part 5A: Analytics, Measurement and Mathematical Foundations

**Date:** 27 December 2026  
**Status:** Complete — teaching text and visual direction author-approved on 27 December 2026; Part 5 label subsequently confirmed. Only DNAI-064 and DNAI-074 are authorised for evaluation-only generation.  
**Scope:** DNAI-058–67.  
**Previous checkpoint:** Pass 6 and Part 4 overview/recap author-approved.  
**Architecture:** Canonical order and IDs preserved.

## 1. Deliverables

| Topic | Primary teaching responsibility |
|---|---|
| [DNAI-058 — Descriptive, Diagnostic, Predictive and Prescriptive Analytics](../topics/DNAI-058-descriptive-diagnostic-predictive-and-prescriptive-analytics.md) | Four analytical question types and the limits of their claims. |
| [DNAI-059 — Measurement, Metrics and KPIs](../topics/DNAI-059-measurement-metrics-and-kpis.md) | Operational definitions, measures, metrics and goal-linked KPIs. |
| [DNAI-060 — Data Visualisation](../topics/DNAI-060-data-visualisation.md) | Visual encoding for comparison, change, relationships and interpretation. |
| [DNAI-061 — Mathematical Thinking, Algebra and Notation](../topics/DNAI-061-mathematical-thinking-algebra-and-notation.md) | Beginner bridge to variables, expressions, equations and symbolic reasoning. |
| [DNAI-062 — Functions, Graphs and Change](../topics/DNAI-062-functions-graphs-and-change.md) | Input-output relationships, graphs, slope and intuitive change. |
| [DNAI-063 — Vectors and Matrices](../topics/DNAI-063-vectors-and-matrices.md) | Ordered collections, dimensions, feature vectors and matrices. |
| [DNAI-064 — Calculus, Gradients and Optimisation](../topics/DNAI-064-calculus-gradients-and-optimisation.md) | Derivatives, gradients, objectives and the intuition of optimisation. |
| [DNAI-065 — Probability](../topics/DNAI-065-probability.md) | Events, outcomes, probability and uncertainty under assumptions. |
| [DNAI-066 — Distributions](../topics/DNAI-066-distributions.md) | How probability or observed frequency is spread over possible values. |
| [DNAI-067 — Sampling](../topics/DNAI-067-sampling.md) | Population, sample, selection methods, representativeness and sampling bias. |

Each blueprint includes its teaching responsibility, beginner explanation, purpose, example, limits, conceptual completeness prompts, boundaries, prerequisites, sequence hand-off, visual brief and companion-page direction. The author reviewed DNAI-058–67 as a connected sequence and approved their teaching text and concept-specific visual direction. The Part 5 label has since been author-confirmed as `LEARNING FROM DATA • DNAI-XXX`. This does not release image generation for the full DNAI-058–67 batch; only selected evaluation topics DNAI-064 and DNAI-074 are authorised.

## 2. Learning progression and coherence

- **DNAI-057 → DNAI-058:** move from responsibly managed data to the questions analytics can answer.
- **DNAI-058 → DNAI-059:** turn an analytical question into clearly defined measures and indicators.
- **DNAI-059 → DNAI-060:** communicate measures and patterns visually without distorting their meaning.
- **DNAI-060 → DNAI-061:** establish the mathematical language needed to reason precisely about quantities and relationships.
- **DNAI-061 → DNAI-062:** move from symbolic expressions to functions and their graphical behaviour.
- **DNAI-062 → DNAI-063:** extend from one input-output relationship to collections of values and multiple features.
- **DNAI-063 → DNAI-064:** introduce rates of change, gradients and the idea of improving an objective.
- **DNAI-064 → DNAI-065:** move from mathematical relationships and optimisation to reasoning about uncertain outcomes.
- **DNAI-065 → DNAI-066:** extend a probability for an event to a distribution over possible values.
- **DNAI-066 → DNAI-067:** move from theoretical or observed distributions to the practical problem of observing only a subset of a population.
- **DNAI-067 → DNAI-068:** prepare the reader to summarise an observed sample before making broader claims.

The Part 5 architecture deliberately introduces four mathematical foundations before probability and statistics. This batch makes the bridge explicit for beginners rather than assuming prior algebra, graph, vector or calculus fluency.

## 3. Important boundaries protected

- Analytics categories describe question types; they are not a mandatory pipeline.
- Diagnostic investigation does not prove causation; later topics on correlation, regression, experiments, bias and confounding carry that responsibility.
- A metric is not automatically a KPI; KPIs are selected because they relate to an objective.
- Data visualisation is distinct from general data representation and encoding.
- Algebra and notation establish the symbolic language; functions and graphs explain input-output relationships.
- Vectors and matrices teach mathematical objects and dimensions; DNAI-091 Vectors and Embeddings must later teach learned representations without reteaching matrix foundations.
- Calculus and gradients provide intuition for change and optimisation; DNAI-083 applies optimisation to model training without repeating the mathematical foundation.
- Probability concerns uncertain events under assumptions; distributions describe how probability is spread over values.
- Sampling selects observations from a population; random assignment in experiments is a different operation and is reserved for DNAI-072.
- Sample size alone does not repair selection bias, measurement error or non-response.

## 4. Vision and quality review

The batch follows the project principles:

- Durable concepts precede specialist methods, software and vendor terminology.
- Mathematical foundations are explicit and beginner-oriented, without turning Part 5 into a complete school mathematics course.
- One primary teaching responsibility is assigned to each topic.
- Each visual brief uses a concept-specific mental model; no common panel template or word quota is imposed.
- Companion pages are reserved for fuller explanation, qualifications and secondary examples.
- Uncertainty, assumptions, context and limits are stated where they materially affect interpretation.
- No split, merge, reorder or additional concept is recommended.

## 5. Open items and gates

1. Part 5 series label is confirmed centrally in PROJECT_BIBLE.md. Selected evaluation topics DNAI-064 and DNAI-074 are eligible; the remaining topics retain their separate production gates.
2. No images or reader pages are created in this pass.
3. Book-wide visual production remains separately gated by `VISUAL_PRODUCTION_PLAN.md`.




## 6. Next step

Pass 7 is accepted. Pass 8 — Part 5B (DNAI-068–75) and the Part 5 overview/recap have now been prepared as editorial drafts; see PASS_8_PART_5B_COMPLETION.md.
