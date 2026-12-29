# DNAI-071 — Correlation, Regression and Causation

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from Data and Making Decisions; fourteenth concept.
- **Prerequisites:** DNAI-058 Analytics; DNAI-062 Functions, Graphs and Change; DNAI-065 Probability; DNAI-068 Descriptive Statistics; DNAI-069 Estimation and Uncertainty; DNAI-070 Hypothesis Testing.
- **Previous and next:** DNAI-070 → DNAI-071 → DNAI-072 Experiments and A/B Testing.
- **Required visual header label:** Part 5 series label remains unconfirmed. Do not invent a label or generate an image.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / explanatory.
- **Why this concept needs its own page:** Relationships between variables are central to analysis, but association, prediction and cause are often confused.
- **Central idea:** Correlation describes how variables vary together, regression models relationships for explanation or prediction, and causation concerns whether changing one factor produces a change in another.
- **Beginner-friendly explanation:** **Correlation** describes the direction and strength of an association between variables. It does not tell us why they are associated. **Regression** represents a relationship between an outcome and one or more explanatory variables; it can summarise associations, adjust for measured variables or support prediction, depending on its design and assumptions. A regression coefficient is not automatically a causal effect. **Causation** asks what would happen to an outcome if a factor were changed while relevant alternatives were controlled or accounted for. Establishing this requires a suitable design and assumptions, not merely a strong correlation or a well-fitting model.
- **Why it matters:** Confusing association with cause can lead to ineffective or harmful decisions.
- **Example:** Ice-cream sales and swimming incidents may rise together in warm weather. Temperature and seasonal activity may influence both; the correlation alone does not show that buying ice cream causes incidents.
- **Limits / common confusion:** Correlation may be nonlinear, affected by outliers or restricted ranges. Regression can extrapolate poorly and depends on model assumptions. Confounding, reverse causality and selection effects can create misleading associations. Causal inference requires explicit assumptions and evidence.
- **Remember:** Association describes a pattern; causal claims need a design and argument that rule out plausible alternatives.

### Conceptual completeness check
- Distinguish correlation, regression and causation.
- Explain direction and strength of association.
- Describe regression as a model, not inherently a causal method.
- Introduce confounding and reverse causality intuitively.
- Connect causal claims to experimental design and assumptions.

## 3. Boundaries and coherence
- **This page teaches:** Association, correlation, regression and the distinction between predictive/explanatory modelling and causal effects.
- **It does not teach:** Full regression diagnostics, causal graphical models, experimental execution or a complete treatment of confounding.
- **Earlier ideas:** Functions, distributions, sampling, estimation and hypothesis testing.
- **Later ideas:** Experiments and A/B testing (DNAI-072), bias and confounding (DNAI-073), and forecasting (DNAI-074).
- **Related boundaries:** DNAI-070 evaluates evidence against a null model; DNAI-071 interprets relationships. DNAI-072 explains random assignment as a design for causal comparison. DNAI-073 develops systematic bias and confounding in more depth.
- **Sequence hand-off:** To learn whether an intervention caused a difference, examine how experiments create comparable groups.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Three questions must remain distinct: do variables move together, can a relationship be modelled, and does changing one factor cause an outcome to change?
- **Main visual:** Use a scatterplot to show association, a simple fitted line to represent regression, and a separate causal sketch showing a third factor influencing both variables. Make the causal distinction explicit rather than implying that the line proves cause.
- **Reading path:** Paired observations → association pattern → fitted relationship → possible alternative explanation → causal question.
- **Essential labels:** CORRELATION; REGRESSION MODEL; POSSIBLE CONFOUNDER; CAUSAL CLAIM.
- **Takeaway:** A relationship in data is not, by itself, evidence that one variable causes the other.
- **Must show:** A plausible third variable that can influence both correlated variables.
- **Must not imply:** Correlation is causation, regression coefficients are automatically causal effects, or a fitted line explains every observation.
- **Omit:** Advanced regression equations and causal graph notation.
- **Density:** One scatterplot plus one small causal example; avoid a crowded collection of chart types.

## 5. Companion reader page
Explain positive, negative and weak association, outliers and nonlinear relationships; introduce regression as a model with residuals and assumptions at a high level. Discuss confounding, reverse causality and prediction versus causal explanation. Link DNAI-070, DNAI-072, DNAI-073 and DNAI-074.

## 6. Review and approval
- Teaching text: Author-approved for editorial content.
- Architecture and boundary review: Author-approved as part of the integrated Part 5 sequence.
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 27 December 2026.

## 7. Production record
Editorial content and visual direction author-approved. Part 5 series label remains unconfirmed; visual production is not released.
