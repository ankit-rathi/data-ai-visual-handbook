# DNAI-069 — Estimation and Uncertainty

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from Data and Making Decisions; twelfth concept.
- **Prerequisites:** DNAI-065 Probability; DNAI-066 Distributions; DNAI-067 Sampling; DNAI-068 Descriptive Statistics.
- **Previous and next:** DNAI-068 → DNAI-069 → DNAI-070 Hypothesis Testing.
- **Required visual header label:** Part 5 series label remains unconfirmed. Do not invent a label or generate an image.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / explanatory.
- **Why this concept needs its own page:** A sample rarely gives the exact population value. Readers need to understand the difference between an estimate and the unknown quantity it is intended to approximate.
- **Central idea:** Estimation uses sample evidence to approximate an unknown population quantity, while uncertainty describes how much that estimate could vary under the sampling process and assumptions.
- **Beginner-friendly explanation:** A **parameter** describes a population, such as its true average. A **statistic** is calculated from a sample. An **estimator** is a rule or method for using sample data to estimate a parameter; the resulting value is an **estimate**. Different samples usually produce different estimates. A standard error describes the typical sampling variability of an estimator under a specified model. An interval estimate gives a range of plausible values using a method with stated assumptions. A confidence interval is produced by a procedure that, over repeated samples under its assumptions, captures the fixed population parameter at its stated long-run rate. It is not a probability statement that the already-computed interval contains the parameter.
- **Why it matters:** Decisions based on samples should reflect both the estimated value and the uncertainty around it.
- **Example:** A poll estimates that 52% of a defined population supports a proposal. The estimate should be reported with an uncertainty interval and the survey's population, sampling method and date—not as an exact measurement of every person's view.
- **Limits / common confusion:** A narrow interval does not correct a biased sample, poor measurement or a misspecified model. Confidence intervals and Bayesian credible intervals have different interpretations. Uncertainty calculations are conditional on assumptions and the data-generation process.
- **Remember:** An estimate is not the unknown truth; uncertainty tells us how much confidence the method warrants.

### Conceptual completeness check
- Distinguish population parameters, sample statistics, estimators and estimates.
- Explain why estimates vary across samples.
- Introduce standard error and interval estimates intuitively.
- State the frequentist interpretation of a confidence interval accurately.
- Recognise that uncertainty intervals do not repair bias or poor measurement.

## 3. Boundaries and coherence
- **This page teaches:** Sample-based estimation, sampling variability, standard error and interval estimates at an intuitive level.
- **It does not teach:** Full mathematical derivations, detailed Bayesian inference, p-values or the complete theory of hypothesis testing.
- **Earlier ideas:** Probability, distributions, sampling and descriptive summaries.
- **Later ideas:** Hypothesis testing (DNAI-070), causal analysis (DNAI-071–73) and forecasting (DNAI-074).
- **Related boundaries:** DNAI-067 explains how samples are selected; DNAI-069 explains how sample results estimate population quantities. DNAI-070 evaluates evidence against a stated hypothesis. Bias and confounding (DNAI-073) explain why a precise estimate may still be systematically wrong.
- **Sequence hand-off:** Having learned how to express uncertainty around an estimate, the reader can now examine how evidence is assessed against a specific claim.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Repeated samples produce a spread of estimates around an unknown population quantity.
- **Main visual:** Show a population parameter as a fixed reference, several samples drawn from it, their differing estimates, and intervals that vary from sample to sample. Keep the long-run interpretation clear and avoid treating the parameter as moving.
- **Reading path:** Population → repeated samples → estimates → sampling variability → interval interpretation.
- **Essential labels:** POPULATION PARAMETER; SAMPLE; ESTIMATE; SAMPLING VARIABILITY; INTERVAL.
- **Takeaway:** An estimate should be read together with its uncertainty and assumptions.
- **Must show:** The population parameter is fixed in the illustration while sample estimates vary.
- **Must not imply:** A 95% confidence interval has a 95% probability of containing the fixed parameter after it has been calculated, or that intervals account for every source of error.
- **Omit:** Long formulae, p-value diagrams and Bayesian/frequentist debates beyond the essential distinction.
- **Density:** One repeated-sampling picture and one interval interpretation; keep the fixed-versus-variable distinction prominent.

## 5. Companion reader page
Develop a simple repeated-sampling example, explain standard error versus standard deviation, and distinguish confidence intervals from Bayesian credible intervals without overloading the first introduction. Discuss assumptions, sample size, precision, bias and measurement error. Link DNAI-065–68, DNAI-070 and DNAI-073.

## 6. Review and approval
- Teaching text: Author-approved for editorial content.
- Architecture and boundary review: Author-approved as part of the integrated Part 5 sequence.
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 27 December 2026.

## 7. Production record
Editorial content and visual direction author-approved. Part 5 series label remains unconfirmed; visual production is not released.
