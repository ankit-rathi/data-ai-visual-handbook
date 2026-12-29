# DNAI-065 — Probability

## 1. Identity and place in the book
- **Part / position:** Part 5; eighth concept.
- **Slug:** probability
- **Required visual header label:** Part 5 series label unconfirmed; do not invent.
- **Prerequisites:** DNAI-008 Data Types, Values and Units; DNAI-061 Mathematical Thinking, Algebra and Notation.
- **Previous and next:** DNAI-064 → DNAI-065 → DNAI-066 Distributions.

## 2. Teaching responsibility
- **Teaching shape:** Foundational.
- **Why this concept needs its own page:** Probability is the language used to reason about uncertain outcomes and underpins distributions, inference, prediction and machine learning.
- **Central idea:** Probability quantifies uncertainty about outcomes using values from 0 to 1, where 0 represents impossibility and 1 represents certainty within the model or assumptions.
- **Beginner-friendly explanation:** An **outcome** is one possible result of a process; an **event** is a set of outcomes we care about. Probability assigns a number between 0 and 1 to an event to express how likely it is under a specified model or interpretation. A value near 0 means less likely; a value near 1 means more likely. Probabilities can be estimated from equally likely outcomes, from long-run frequencies, or from a model informed by evidence and assumptions. The **complement** of an event is that it does not occur, so its probability is one minus the event's probability. If two events cannot happen together, they are mutually exclusive; if one event changes the probability of another, they are dependent. Conditional probability asks how likely an event is given that another event is known to have occurred.
- **Why it matters:** Real-world data is variable and incomplete. Probability provides a disciplined way to express uncertainty rather than hiding it behind a single prediction.
- **Example:** If a fair six-sided die is assumed, the probability of rolling an even number is 3 out of 6, or 0.5. The answer depends on the fairness assumption.
- **Limits / common confusion:** A probability is not a promise about one individual outcome. A 70% chance does not mean an event must happen seven times in the next ten cases. Probabilities depend on the event definition, information and assumptions; observed frequency is not automatically the true probability.
- **Remember:** Probability describes uncertainty under stated assumptions; it does not remove uncertainty.

### Conceptual completeness check
- Explain outcomes, events and probability values.
- Connect probability to uncertainty and assumptions.
- Calculate a simple probability from equally likely outcomes.
- Understand complements and conditional probability intuitively.
- Recognise the difference between probability and certainty in a single case.

## 3. Boundaries and coherence
- **This page teaches:** Events, outcomes, probability scale, equally likely outcomes, frequency intuition, complements, mutual exclusivity, dependence and conditional probability.
- **It does not teach:** Full probability axioms, combinatorics, Bayes' theorem in depth, random-variable distributions or statistical inference.
- **Earlier ideas:** Mathematical notation and quantities.
- **Later ideas:** Distributions, sampling, descriptive statistics, estimation and hypothesis testing.
- **Related boundaries:** DNAI-066 studies how probabilities are distributed across possible values. DNAI-069 develops uncertainty in estimates. DNAI-073 addresses bias/confounding, not probability definitions.
- **Sequence hand-off:** Probabilities over possible values form distributions; the next concept shows how likelihood is spread across outcomes.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Probability as a share of possible outcomes, with a scale from impossible to certain.
- **Main visual:** Fair die outcomes grouped into even and odd, with three of six outcomes highlighted; add complement relationship.
- **Reading path:** Possible outcomes → event of interest → favourable share → probability scale.
- **Essential labels:** OUTCOME; EVENT; P = 0; P = 0.5; P = 1; COMPLEMENT.
- **Takeaway:** Probability measures how likely an event is under stated assumptions—not what must happen next.
- **Must show:** Assumption of equally likely die outcomes.
- **Must not imply:** Every real-world outcome is equally likely or 0.5 means “half of one event”.
- **Omit:** Dense notation, advanced theorem list and gambling examples.
- **Density:** One simple sample space and probability scale.

## 5. Companion reader page
Explain frequency and model-based interpretations, conditional probability with a clear everyday example, independence versus mutual exclusivity, and why assumptions matter. Introduce notation only where it clarifies. Link DNAI-066, DNAI-067, DNAI-069 and DNAI-070.

## 6. Review and approval
- Teaching text: Author-approved for editorial content
- Architecture and boundary review: Reviewed — no change proposed
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Editorial content and visual direction approved. Image production remains blocked until the Part 5 series label is confirmed centrally.
