# DNAI-085 — Overfitting, Underfitting and Regularisation

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-085 — Overfitting, Underfitting and Regularisation
- **Part / position:** Part 6 — Machine learning; tenth concept.
- **Required visual header label:** `MACHINE LEARNING • DNAI-085`.
- **Prerequisites:** DNAI-081 Training, Validation and Test Data; DNAI-082 Models, Parameters, Loss and Objectives; DNAI-083 Model Training and Optimisation; DNAI-084 Generalisation.
- **Previous and next:** DNAI-084 → DNAI-085 → DNAI-086.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / foundational.
- **Why this concept needs its own page:** Generalisation is the goal of learning. Readers now need to understand two common ways a model can fail to generalise and one broad family of techniques used to discourage excessive fitting.
- **Central idea:** Underfitting happens when a model fails to capture useful patterns; overfitting happens when it fits the training examples too closely, including noise or accidental details; regularisation discourages unnecessary complexity to help improve performance on unseen data.
- **Beginner-friendly explanation:** A model should learn patterns that are useful beyond the examples used to train it. An **underfit** model is too limited, or insufficiently trained, to capture important patterns. It performs poorly even on the training examples. An **overfit** model adapts too closely to the training examples, including random variation or accidental clues. It can perform very well on training data but worse on new examples. A model that generalises well captures the useful pattern without memorising the particular sample. **Regularisation** refers to techniques that discourage overly complex solutions or limit how closely a model can fit the training data. It may involve penalising large parameter values, limiting model complexity or stopping training when further fitting no longer helps. Too much regularisation can make a model underfit.
- **Why it matters:** Training performance alone can make an overfit model look successful. Comparing training and validation behaviour helps reveal whether a model is learning a transferable pattern.
- **Example:** Imagine fitting a curve to measurements of plant growth. A very simple straight line may miss a curved growth pattern (underfitting). A highly wiggly curve may pass through every noisy measurement but predict new plants poorly (overfitting). A more restrained curve may capture the broad pattern without following every fluctuation.
- **Limits / common confusion:** Overfitting is not simply “a large model”; it depends on data, model capacity, training, noise and regularisation. Regularisation reduces some risks but cannot repair invalid labels, leakage or unrepresentative data. A validation score is evidence for model selection, not a final unbiased test result.
- **What the reader should remember:** A useful model learns the signal without fitting the noise; regularisation can help, but too much restraint can also hide real patterns.

### Conceptual completeness check
- Distinguish underfitting from overfitting.
- Relate both to performance on training versus unseen examples.
- Explain the purpose of regularisation without turning it into a catalogue of algorithms.
- Recognise that the right balance depends on the data and intended use.
- Keep validation and test roles distinct.

## 3. Boundaries and coherence
- **This page teaches:** Underfitting, overfitting, the generalisation gap as a diagnostic clue, and the purpose/trade-off of regularisation.
- **It does not teach:** Detailed derivations of bias and variance, a catalogue of regularisation methods, hyperparameter-search algorithms or neural-network-specific techniques.
- **Earlier ideas:** DNAI-081 defines data splits; DNAI-082 defines models and objectives; DNAI-083 explains training; DNAI-084 establishes generalisation.
- **Later ideas:** DNAI-086 explains leakage; DNAI-087 explains changed data conditions; DNAI-092 develops evaluation and calibration.
- **Related boundaries:** DNAI-084 explains the goal of performance on unseen examples; this page explains common fitting failures. DNAI-086 is about invalid information entering development/evaluation, not ordinary model complexity.
- **Sequence hand-off:** Even a well-balanced model can appear successful for the wrong reason if information leaked into its development data. The next concept examines that risk.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A model can be too simple to learn the pattern, appropriately simple enough to generalise, or so fitted to the training examples that it follows noise.
- **Main visual:** A concept-led comparison of underfit, balanced and overfit curves against the same noisy observations, with a few unseen examples showing how each pattern transfers. A small annotation may show regularisation as a restraint on unnecessary complexity.
- **Reading path:** Training examples → different fitted patterns → unseen examples → generalisation outcome → role of regularisation.
- **Essential labels:** UNDERFITTING; USEFUL FIT; OVERFITTING; TRAINING EXAMPLES; NEW EXAMPLES; REGULARISATION.
- **Takeaway:** The goal is not to memorise the training data, but to learn a pattern that works on new examples.
- **Must show:** Underfitting performs poorly even on training data; overfitting can fit training data while failing on new examples; regularisation is a trade-off, not a guarantee.
- **Must not imply:** The most complex model is always best; all training fit is bad; regularisation always improves results.
- **Omit:** Formula-heavy bias–variance derivations, method catalogues and hyperparameter-tuning dashboards.
- **Density intention:** One comparison using the same data, with just enough unseen examples to make the difference visible.

## 5. Companion reader page
Explain training/validation patterns, how complexity and data quality affect fitting, examples of regularisation, and why excessive regularisation can underfit. Clarify the relationship to validation-based model selection and held-out testing. Link DNAI-081–84, DNAI-086 and DNAI-092.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-085`; image generation remains subject to the separate book-wide production gates.
