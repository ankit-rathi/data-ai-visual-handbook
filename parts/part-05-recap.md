# Part 5 Recap — From Evidence to Decisions

**Page type:** Part recap  
**Part:** 5 — Concepts 58–75  
**Status:** Editorial draft prepared in Pass 8; awaiting author review

Part 5 has shown that using data well is not simply a matter of calculating a number or building a chart. It is a connected act of reasoning: frame the question, understand the observations, assess the evidence, recognise uncertainty and choose an action with its consequences in view.

## Reconstruct the journey

**Start with the question.** Descriptive analytics asks what happened; diagnostic analytics investigates possible explanations; predictive analytics estimates what may happen; prescriptive analytics explores possible actions. These are different kinds of questions, not mandatory stages.

**Make the quantities meaningful.** Measurement needs a defined property and method. Metrics quantify something of interest; a KPI is a metric chosen because it relates to an important objective. Visualisation encodes values and relationships so people can perceive patterns—but the visual form and scale can influence interpretation.

**Use mathematical language.** Algebra expresses quantities and relationships with symbols. Functions connect inputs to outputs; graphs make those relationships visible. Vectors and matrices organise values and transformations. Calculus describes change, while gradients and optimisation help identify ways to improve a defined objective.

**Understand uncertainty and data.** Probability describes uncertainty under assumptions. A distribution shows how probability or observed frequency is spread across possible values. Sampling selects observations from a population; the selection process matters, not just the sample size. Descriptive statistics then summarise the observed data through centre, spread, position and shape.

**Move from sample to claim.** Estimation uses sample evidence to approximate an unknown population quantity and expresses uncertainty around that estimate. Hypothesis testing asks how unusual the observed evidence would be under a specified null model. A p-value is conditional on that model; it is not the probability that the null hypothesis is true.

**Separate relationships from causes.** Correlation describes variables that move together. Regression models relationships for explanation or prediction. Neither automatically establishes causation. Experiments use deliberate assignment to conditions to create a stronger comparison; random sampling and random assignment are different operations. Bias and confounding can still distort evidence, so the way data is collected, measured and analysed must be examined.

**Look forward, then choose.** A time series preserves the order of observations and may contain trend, seasonality, cycles and irregular variation. Forecasts estimate possible future values and should be evaluated using information that would have been available at the time. Decision analysis then compares alternatives in light of objectives, consequences, constraints, probabilities and trade-offs.

## Distinctions worth keeping

| Do not confuse | Keep the distinction clear |
|---|---|
| Analytics question types | Complementary ways to ask questions, not a fixed four-step pipeline. |
| Metric and KPI | A KPI is a metric selected because it tracks progress toward an important objective. |
| Statistical summary and estimate | A summary describes observed data; an estimate uses sample evidence to infer a population quantity. |
| Standard deviation and standard error | Standard deviation describes spread among observations; standard error describes sampling variability of an estimator under a model. |
| Confidence interval and probability statement | A confidence procedure has a long-run coverage interpretation; a computed frequentist interval is not a 95% probability statement about a fixed parameter. |
| P-value and probability a hypothesis is true | A p-value is calculated assuming the null model and its assumptions. |
| Correlation, regression and causation | Association, a model of relationships, and a claim about the effect of changing a factor are different things. |
| Sampling and random assignment | Sampling determines who or what is observed; assignment determines which condition study units receive. |
| Random error and bias | Random variation can decrease with more data; systematic bias does not automatically disappear. |
| Forecast and decision | A forecast estimates possible futures; a decision selects an action using objectives and trade-offs. |
| Optimisation and decision analysis | Optimisation improves a defined objective; decision analysis makes the broader choice context and values explicit. |

## A practical evidence check

Before accepting an analytical claim or acting on it, ask:

1. **Question:** What is being asked—description, explanation, prediction or action?
2. **Measurement:** What exactly was measured, and how was it defined?
3. **Coverage:** Who or what is represented, and who or what may be missing?
4. **Method:** Does the analysis fit the question and the way the data was produced?
5. **Uncertainty:** How much could the result vary, and which assumptions matter?
6. **Alternatives:** Could bias, confounding, a changing pattern or another explanation account for the result?
7. **Decision:** Which objectives, constraints, consequences and risks determine what should be done?

## Carry this into Part 6

Machine learning builds models that learn patterns from data. Its methods rely on many foundations from this Part: problem framing, variables, functions, vectors, optimisation, probability, sampling, estimation and evaluation. The next Part will apply these ideas to learning systems—but a model's output remains evidence to interpret, not an automatic decision.

**The central lesson:** sound decisions do not come from data alone. They come from careful questions, appropriate methods, honest uncertainty and explicit responsibility for the choices that follow.
