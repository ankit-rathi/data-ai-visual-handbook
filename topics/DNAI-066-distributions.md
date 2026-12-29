# DNAI-066 — Distributions

## 1. Identity and place in the book
- **Part / position:** Part 5; ninth concept.
- **Slug:** distributions
- **Required visual header label:** Part 5 series label unconfirmed; do not invent.
- **Prerequisites:** DNAI-008 Data Types, Values and Units; DNAI-061 Mathematical Thinking, Algebra and Notation; DNAI-065 Probability.
- **Previous and next:** DNAI-065 → DNAI-066 → DNAI-067 Sampling.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** A single probability is not enough to describe a variable that can take many values. Readers need to understand how probability or observed frequency is spread across possible values.
- **Central idea:** A distribution describes the possible values of a variable and how probability or frequency is allocated across those values.
- **Beginner-friendly explanation:** A **random variable** represents a numerical outcome of an uncertain process. Its **distribution** describes which values it can take and how likely those values are. For discrete values, probabilities can be assigned to individual outcomes; for continuous values, probability is associated with intervals, and a probability density describes how probability is concentrated. A distribution can be understood by its shape, centre, spread and unusual values. Different distributions represent different patterns: values may cluster near a centre, be skewed, have several peaks or have long tails. A histogram of observed data can suggest a distribution, but it is not identical to the underlying probability model.
- **Why it matters:** Distributions help describe variation, set expectations, compare groups and understand the uncertainty behind statistical conclusions.
- **Example:** Daily delivery times may cluster around a typical duration but include a long right tail when occasional delays occur. The average alone hides that shape.
- **Limits / common confusion:** A normal or bell-shaped distribution is not universal. A histogram depends on sample size and bin choices. A probability density's height is not itself the probability at a single continuous value; area over an interval represents probability.
- **Remember:** A distribution shows the full pattern of possible values and their likelihood or frequency—not just one average.

### Conceptual completeness check
- Explain random variable and distribution.
- Connect probability to spread over values.
- Read centre, spread, skew and tails in a simple plot.
- Understand why distribution shape matters beyond an average.
- Recognise model versus observed histogram and discrete versus continuous cases.

## 3. Boundaries and coherence
- **This page teaches:** Random variables, discrete/continuous outcomes, probability distributions, frequency distributions, shape, centre, spread, skew and tails.
- **It does not teach:** Full catalogue of named distributions, parameter estimation, sampling distributions or advanced density mathematics.
- **Earlier ideas:** Probability and mathematical notation.
- **Later ideas:** Sampling and descriptive statistics, estimation and inference.
- **Related boundaries:** DNAI-068 focuses on numerical summaries of observed data; this page focuses on the overall distribution pattern. DNAI-069 introduces sampling distributions and uncertainty in estimates at an intuitive level.
- **Sequence hand-off:** We often observe only some cases from a larger process; sampling explains how those observations are selected and what they can tell us.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Many possible values form a pattern; centre and spread alone do not tell the whole story.
- **Main visual:** Delivery-time histogram with a long right tail, accompanied by a simple smooth distribution curve only if clearly distinguished from observed counts.
- **Reading path:** Possible values → frequency/probability → shape → centre and spread → tail.
- **Essential labels:** VALUE; FREQUENCY; CENTRE; SPREAD; SKEW / TAIL.
- **Takeaway:** A distribution reveals how values vary, not just where their average sits.
- **Must show:** Difference between observed histogram and conceptual probability distribution.
- **Must not imply:** Every distribution is bell-shaped or histogram bins are exact probabilities.
- **Omit:** Formula catalogue and excessive named distributions.
- **Density:** One intuitive distribution and a few annotated shape features.

## 5. Companion reader page
Explain discrete and continuous variables, probability mass versus density conceptually, histograms, empirical distributions, skew and tails. Include why averages can hide important structure. Link DNAI-065, DNAI-067–70 and DNAI-074.

## 6. Review and approval
- Teaching text: Author-approved for editorial content
- Architecture and boundary review: Reviewed — no change proposed
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Editorial content and visual direction approved. Image production remains blocked until the Part 5 series label is confirmed centrally.
