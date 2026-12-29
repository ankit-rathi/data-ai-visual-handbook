# DNAI-058 — Descriptive, Diagnostic, Predictive and Prescriptive Analytics

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from Data and Making Decisions; first concept.
- **Slug:** descriptive-diagnostic-predictive-and-prescriptive-analytics
- **Required visual header label:** Part 5 series label is not confirmed in `PROJECT_BIBLE.md`. Do not invent a label or generate an image.
- **Prerequisites:** DNAI-005 Information; DNAI-006 Context and Meaning; DNAI-032 SQL and Queries; DNAI-043 Deploying and Operating Data Systems; DNAI-057 Data Stewardship and Governance.
- **Previous and next:** DNAI-057 → DNAI-058 → DNAI-059 Measurement, Metrics and KPIs.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / process.
- **Why this concept needs its own page:** Readers need a map of the questions analytics can answer before learning specific measures, visualisations, statistics or decision methods.
- **Central idea:** Analytics uses data to describe what happened, investigate why it happened, estimate what may happen and explore what actions could produce desired outcomes.
- **Beginner-friendly explanation:** Analytics is the disciplined use of data, reasoning and methods to answer questions and support decisions. Four common question types provide a useful progression. **Descriptive** analytics summarises what happened or what is happening. **Diagnostic** analytics investigates possible reasons and contributing factors. **Predictive** analytics estimates what may happen under stated assumptions. **Prescriptive** analytics compares possible actions in light of objectives, constraints and trade-offs. These are complementary ways of asking questions, not a compulsory four-stage pipeline. A project may use one, several or revisit them as new questions arise.
- **Why it matters:** Naming the question helps select suitable evidence and methods. A chart of past sales cannot, by itself, explain causes or prescribe an action.
- **Example:** A retailer first sees that returns increased (descriptive), investigates which products, channels or conditions are associated with the rise (diagnostic), estimates future return volume (predictive), then compares policy or product changes under cost and customer constraints (prescriptive).
- **Limits / common confusion:** Diagnostic analysis does not automatically establish causation. Predictive results are uncertain and depend on data and assumptions. Prescriptive recommendations depend on objectives, constraints and values that may be contested. The categories overlap in practice.
- **Remember:** Start with the decision question; do not claim that one kind of analysis answers every kind of question.

### Conceptual completeness check
- Explain the four question types and distinguish their claims.
- Connect analysis to context, data quality and decisions.
- Trace one business question through the four lenses.
- Understand why method choice depends on the question.
- Recognise uncertainty, confounding and value-laden trade-offs.

## 3. Boundaries and coherence
- **This page teaches:** The four analytics question types, their outputs and limits.
- **It does not teach:** Specific statistical tests, forecasting algorithms, causal inference methods, optimisation algorithms or dashboard design.
- **Earlier ideas:** Information and context; querying data; reliable data systems; governance and stewardship.
- **Later ideas:** Metrics (DNAI-059), visualisation (DNAI-060), mathematics and statistics (DNAI-061–70), causal reasoning and experiments (DNAI-071–73), forecasting (DNAI-074) and decision analysis (DNAI-075).
- **Related boundaries:** Diagnostic investigation may generate causal hypotheses but does not prove them; DNAI-071–73 develop correlation, causation, experiments, bias and confounding. Prediction estimates outcomes; DNAI-074 develops forecasting. Prescriptive analytics frames action choices; DNAI-075 develops decision analysis.
- **Sequence hand-off:** Once readers can name the kind of question, they need to define what to measure and how to judge progress.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Four distinct questions arranged as a progression from looking back to choosing forward.
- **Main visual:** Retail returns example with four clearly differentiated question-and-output pairs.
- **Reading path:** What happened? → Why might it have happened? → What may happen? → What could we do?
- **Essential labels:** DESCRIBE; INVESTIGATE; PREDICT; CHOOSE / RECOMMEND.
- **Takeaway:** The question determines the kind of analysis—and the strength of claim.
- **Must show:** Different question types and their outputs; uncertainty around explanations and predictions.
- **Must not imply:** A mandatory linear pipeline, certainty, or that association proves cause.
- **Omit:** Named algorithms, equations, dashboard screenshots and exhaustive analytics taxonomy.
- **Density:** Four compact scenes with one shared example; no crowded method catalogue.

## 5. Companion reader page
Explain how the four modes can interact and why a business question should be translated into an analytical question before choosing data or tools. Include a second brief example only if it adds a different perspective. Clarify that diagnostic analysis supports investigation, not causal proof. Link DNAI-059, DNAI-060, DNAI-071–75 and DNAI-092.

## 6. Review and approval
- Teaching text: Author-approved for editorial content
- Architecture and boundary review: Reviewed — no change proposed
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Editorial content and visual direction approved. Image production remains blocked until the Part 5 series label is confirmed centrally.
