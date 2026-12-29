# DNAI-067 — Sampling

## 1. Identity and place in the book
- **Part / position:** Part 5; tenth concept and final concept in Pass 7.
- **Slug:** sampling
- **Required visual header label:** Part 5 series label unconfirmed; do not invent.
- **Prerequisites:** DNAI-002 Observation and Measurement; DNAI-008 Data Types, Values and Units; DNAI-065 Probability; DNAI-066 Distributions.
- **Previous and next:** DNAI-066 → DNAI-067 → DNAI-068 Descriptive Statistics.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / process.
- **Why this concept needs its own page:** Most studies cannot measure every member of a population. Readers need to understand how a sample is selected and why representativeness and selection bias matter before learning statistical summaries and inference.
- **Central idea:** Sampling selects a subset of a population to learn about the larger group, and the method of selection determines what conclusions the sample can support.
- **Beginner-friendly explanation:** A **population** is the full group or process we want to understand; a **sample** is the subset we actually observe. A **sampling frame** is the practical list or mechanism from which units can be selected. A good sample is not simply a large one: it must be selected in a way that suits the question and reduces systematic exclusion or over-representation. In a simple random sample, each eligible unit has a known and equal chance of selection. Other designs—such as stratified, cluster or systematic sampling—may be useful when populations are structured or data collection is costly. A sample statistic, such as an average, varies from sample to sample. That variability is one reason estimates are uncertain.
- **Why it matters:** Decisions based on a sample can be efficient, but biased selection can produce confidently wrong conclusions even with many observations.
- **Example:** A retailer surveys customers who respond to an email. The respondents may differ from customers who ignore email, so the survey may not represent all customers. Randomly inviting a suitable sample and tracking non-response can improve the design, though it does not remove every source of bias.
- **Limits / common confusion:** Random sampling is not the same as random assignment in an experiment. A larger sample can reduce random sampling error but does not automatically fix selection bias, measurement error or non-response. A sample is representative only relative to a defined population, frame, method and time.
- **Remember:** How a sample is chosen matters as much as how many observations it contains.

### Conceptual completeness check
- Distinguish population, sample and sampling frame.
- Connect sampling to probability and distributions.
- Explain why selection method affects inference.
- Compare simple random and stratified sampling at a high level.
- Recognise selection bias, non-response and the limits of sample size.

## 3. Boundaries and coherence
- **This page teaches:** Population, sample, frame, selection, basic sampling designs, sample-to-sample variation and selection bias.
- **It does not teach:** Random assignment, experimental design, detailed survey weighting, power calculations or formal confidence intervals.
- **Earlier ideas:** Measurement, probability and distributions.
- **Later ideas:** Descriptive statistics, estimation, hypothesis testing and experiments.
- **Related boundaries:** DNAI-072 Experiments and A/B Testing covers assignment to treatment groups; sampling selects who or what is observed. DNAI-073 Bias and Confounding develops systematic distortion more broadly. DNAI-069 Estimation and Uncertainty explains uncertainty in sample-based estimates.
- **Sequence hand-off:** Once a sample has been collected, descriptive statistics help summarise what it contains before making claims about the wider population.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A population is the target; a sample is a selected window into it, and the selection path matters.
- **Main visual:** A diverse customer population, a defined sampling frame, a sample selection path, and a highlighted non-response/coverage gap.
- **Reading path:** Population → frame → selection method → sample → cautious conclusion.
- **Essential labels:** POPULATION; SAMPLING FRAME; SAMPLE; RANDOM SELECTION; NON-RESPONSE / COVERAGE.
- **Takeaway:** A large sample is not automatically a representative sample; selection determines what it can tell us.
- **Must show:** A visible path from population through frame to sample, including one plausible source of bias.
- **Must not imply:** Random sampling equals random assignment or that sample size fixes all bias.
- **Omit:** Formulae for sample size, confidence intervals and experiment diagrams.
- **Density:** One sampling funnel with one bias pathway; keep the population and sample distinction unmistakable.

## 5. Companion reader page
Explain simple random, stratified, cluster and systematic sampling at an intuitive level; discuss sampling frames, coverage, non-response and sample variability. Explicitly contrast sampling with random assignment. Link DNAI-065, DNAI-066, DNAI-069, DNAI-070, DNAI-072 and DNAI-073.

## 6. Review and approval
- Teaching text: Author-approved for editorial content
- Architecture and boundary review: Reviewed — sampling versus random assignment explicitly separated
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Editorial content and visual direction approved. Image production remains blocked until the Part 5 series label is confirmed centrally.
