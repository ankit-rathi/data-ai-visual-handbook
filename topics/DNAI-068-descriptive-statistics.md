# DNAI-068 — Descriptive Statistics

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from Data and Making Decisions; eleventh concept.
- **Prerequisites:** DNAI-059 Measurement, Metrics and KPIs; DNAI-065 Probability; DNAI-066 Distributions; DNAI-067 Sampling.
- **Previous and next:** DNAI-067 → DNAI-068 → DNAI-069 Estimation and Uncertainty.
- **Required visual header label:** Part 5 series label remains unconfirmed. Do not invent a label or generate an image.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Readers need to turn a collection of observations into a compact, honest description before attempting to infer what is true beyond the observed data.
- **Central idea:** Descriptive statistics summarise the values and patterns in observed data; they describe the data at hand rather than automatically explaining causes or making claims about a wider population.
- **Beginner-friendly explanation:** A dataset may contain many observations. Descriptive statistics make it easier to understand by summarising its centre, spread, position and shape. The **mean** is the arithmetic average and can be pulled by extreme values. The **median** is the middle value after ordering and is often more resistant to extremes. The **mode** is the most frequent value. Measures such as range, quartiles, interquartile range and standard deviation describe different aspects of spread. Counts, proportions and grouped summaries describe categories. A distribution plot can reveal clusters, gaps, skew and unusual values that a single number hides.
- **Why it matters:** Summaries help people inspect data, compare groups and notice patterns, but the choice of summary affects what they see.
- **Example:** For a set of household incomes, the mean may be much higher than the median because a small number of very high incomes pull the average upward. Reporting both, alongside a measure of spread and the distribution, gives a more faithful picture.
- **Limits / common confusion:** Descriptive statistics do not by themselves establish causation or quantify uncertainty about a population. A summary can hide subgroups, missing values, outliers or data-quality problems. The best statistic depends on the variable, distribution and question.
- **Remember:** A summary is a useful view of the observations, not the whole story.

### Conceptual completeness check
- Distinguish describing observed data from inferring beyond it.
- Explain centre, spread, position and shape in plain language.
- Compare mean, median and mode and when each can mislead.
- Connect numerical summaries to distribution views and unusual values.
- Recognise how grouping, missingness and outliers affect interpretation.

## 3. Boundaries and coherence
- **This page teaches:** Descriptive summaries of observed numerical and categorical data, including centre, spread, position and distribution shape.
- **It does not teach:** Formal estimation, confidence intervals, hypothesis tests, causal inference or a catalogue of statistical formulae.
- **Earlier ideas:** Measurement, probability, distributions and sampling.
- **Later ideas:** Estimation and uncertainty (DNAI-069), hypothesis testing (DNAI-070), and the later causal and decision topics.
- **Related boundaries:** DNAI-059 defines measures and indicators for a purpose; this topic summarises observed values. DNAI-066 explains distributions as a general concept; this topic uses distribution summaries and displays. DNAI-069 explains uncertainty when using a sample to estimate a population quantity.
- **Sequence hand-off:** Once the observed sample has been described, the next question is how confidently its results can inform us about a larger population.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A large set of observations can be understood through several complementary summaries, but no single number captures the whole distribution.
- **Main visual:** A simple ordered set or dot plot with the mean, median and mode marked, paired with a compact spread/shape view. Use an intentionally skewed example so the mean–median difference is visible.
- **Reading path:** Observations → centre → spread and shape → cautious interpretation.
- **Essential labels:** MEAN; MEDIAN; MODE; SPREAD; DISTRIBUTION.
- **Takeaway:** Describe the shape and spread as well as the centre; one summary number is rarely enough.
- **Must show:** How an extreme value can move the mean more than the median.
- **Must not imply:** That the mean is always best, that an outlier is always an error, or that a descriptive summary proves a population-level claim.
- **Omit:** Derivations, inferential formulae and an exhaustive chart catalogue.
- **Density:** One coherent dataset with a few linked summaries; avoid a statistical formula sheet.

## 5. Companion reader page
Explain mean, median, mode, range, quartiles, interquartile range and standard deviation intuitively, with a small worked dataset. Discuss categorical summaries, skew, outliers, missing data and subgroup effects. Link DNAI-059, DNAI-066, DNAI-067 and DNAI-069.

## 6. Review and approval
- Teaching text: Author-approved for editorial content.
- Architecture and boundary review: Author-approved as part of the integrated Part 5 sequence.
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 27 December 2026.

## 7. Production record
Editorial content and visual direction author-approved. Part 5 series label remains unconfirmed; visual production is not released.
