# Whole-Book Readiness Pass 12 — SME and Beginner-Teaching Audit, DNAI-067–099

**Project:** The Visual Handbook of Data & AI — Ankit Rathi / From Data To Decisions  
**Date:** 29 December 2026  
**Scope:** SME and beginner-teaching audit of DNAI-067–099, covering statistical reasoning, decision analysis, ML fundamentals and the start of the generative-AI foundations.  
**Status:** Audit complete; findings recorded; author approvals and production gates preserved.

## Findings

### Statistics and decision reasoning (DNAI-067–075)
- DNAI-067 sampling should distinguish sample selection, sample size, representativeness and sampling variability; more data does not automatically remove selection/measurement bias.
- DNAI-068 descriptive summaries must not let mean/median/spread hide distribution shape, outliers, missingness or subgroup differences. Summary choice depends on data and question.
- DNAI-069 estimation/uncertainty should distinguish estimate, interval and confidence/coverage interpretation; avoid implying an interval gives a universal probability statement about a fixed parameter without its framework.
- DNAI-070 hypothesis testing needs careful interpretation of p-values: conditional on the null model and assumptions, not the probability that the null is true; significance is not effect size, practical importance or causal proof. Prior visual brief correctly identifies this.
- DNAI-071 distinguishes correlation, regression and causal effect; regression coefficients are not inherently causal and assumptions/design matter.
- DNAI-072 properly distinguishes random sampling from random assignment; randomisation supports causal comparison on average but does not fix attrition, measurement, interference, ethical or execution problems.
- DNAI-073 treats statistical bias as systematic distortion and confounding as a particular causal alternative explanation. It should not collapse statistical bias into social/fairness bias, which DNAI-126 addresses.
- DNAI-074 correctly respects temporal order, forecast horizon, uncertainty and time-aware evaluation; random train/test shuffling can leak future information.
- DNAI-075 is the capstone from evidence to choices, with objectives, alternatives, consequences, uncertainty, constraints and values. Expected value is one tool, not a universal decision rule.

### Machine learning (DNAI-076–093)
- DNAI-076 nested AI ⊃ ML ⊃ deep learning map is accurate at the intended conceptual level; AI may be rule-based or hybrid and does not imply human-like understanding.
- DNAI-077 framing should keep prediction-time feature availability, target/label meaning and feature selection clear; poorly framed labels or proxies can make a technically successful model answer the wrong question.
- DNAI-078 supervised learning depends on example/input-target pairs; labels can be noisy, biased or expensive, and a trained model is not guaranteed to generalise.
- DNAI-079 unsupervised learning identifies structure without a target label in the usual framing; it is not automatically objective, causal or useful, and dimensionality reduction can be used in supervised or unsupervised workflows.
- DNAI-080 reinforcement learning distinguishes agent, state, action, reward and environment; reward is a proxy, feedback may be delayed, and RL is not synonymous with the Part 8 agentic-application concept.
- DNAI-081 train/validation/test roles are clearly distinct; split design must respect time, groups, imbalance and leakage. Repeated test-set use weakens independence.
- DNAI-082 model/parameters/loss/objective is a useful bridge. Loss/objective is a chosen proxy, not the full real-world goal; low training loss does not prove usefulness.
- DNAI-083 training loop correctly distinguishes gradient direction (local increase) from the opposite parameter-update direction for loss minimisation. Preserve this mathematical direction/polarity in text and artwork.
- DNAI-084 generalisation is relative to an intended population/environment and supported by held-out evidence, not a universal guarantee.
- DNAI-085 underfit/overfit/regularisation is a balanced comparison; too much regularisation can underfit, and regularisation cannot repair leakage or invalid labels.
- DNAI-086 data leakage is defined by an invalid information boundary (prediction time or evaluation separation), not by mere predictive strength. Keep privacy/security breach distinct.
- DNAI-087 distribution shift/drift should distinguish changed input/target/relationship patterns, observed signals and delayed outcome evidence; drift detection is not automatic proof of performance degradation or root cause.
- DNAI-088 classification/regression is a task-output distinction, not a choice between model families; classification can output probabilities, and threshold decisions have consequences.
- DNAI-089 clustering/dimensionality reduction should not imply all dimensionality reduction is unsupervised or that clusters are natural/true categories. Preserve purpose, representation and interpretability limitations.
- DNAI-090 trees/ensembles should distinguish one interpretable tree from combining models; ensembles do not guarantee accuracy, interpretability or fair outcomes.
- DNAI-091 embeddings are learned vector representations, not search engines or databases. Similarity is task/training-dependent, not proof of semantic equivalence; 2D sketches simplify high-dimensional space.
- DNAI-092 evaluation and calibration correctly distinguish metrics, task/error costs, validation evidence and final test estimate. Calibration concerns group-level predicted probabilities vs observed frequency, not individual certainty.
- DNAI-093 deployment/monitoring distinguishes service health from model quality and offline evaluation from later production evidence; retraining/rollback should be controlled, not automatic.

### Part 7 entry (DNAI-094–099)
- DNAI-094 neural networks and sequence models must remain distinct: not every neural network handles sequences, and sequence models need not be transformers or language-only. Artificial neurons are not literal brain cells.
- DNAI-095 tokenisation accurately explains model-specific token pieces and IDs; tokens are not words or fixed character counts, and multimodal tokenisation/representation differs.
- DNAI-096 next-token prediction is a model distribution conditioned on context followed by selection/append/repeat. A likely continuation is not truth or a fixed lookup.
- DNAI-097 attention should be described as a learned mechanism for weighting/combining information across positions, not human attention or guaranteed causal reasoning. Check query/key/value explanation and causal masking where autoregressive examples appear.
- DNAI-098 transformers are an architecture built around attention and related components, not synonymous with LLMs or all generative AI. Keep architecture, training objective and application separate.
- DNAI-099 foundation models, LLMs and multimodal models are overlapping labels/families rather than a single rigid taxonomy. Avoid a universal size threshold or claims that “foundation” means general-purpose competence.

## Cross-range watchpoints

- DNAI-064 as a prerequisite to DNAI-075 should likely be “helpful” rather than essential; general decision analysis does not require calculus. Carry this to Pass 14.
- DNAI-076's prerequisite list is broad (data, knowledge, algorithms, analytics, math, probability, sampling, decision analysis). Most may be conceptual context rather than hard gates; classify essential/helpful without blocking beginners unnecessarily.
- DNAI-091 embeddings are helpful for some semantic-retrieval approaches but not essential to all information retrieval or semantic search. DNAI-105 can explain keyword, metadata and hybrid approaches too.
- DNAI-105–107 (retrieval/RAG) must distinguish retrieved evidence, search method and generated response; vector search is one option, not a universal prerequisite or guarantee.
- Part 7's 094–099 progression is sound: network/sequence foundations → tokens → prediction → attention → transformer → model families. Avoid repeating model training (Part 6) or prematurely teaching prompting/decoding.
- Existing Part 6/7 approvals remain valid; audit does not revise approved text.

## Recommendations / dispositions

1. Retain architecture and concept responsibilities; no split/merge/reorder justified.
2. Carry the three prerequisite-classification items into Pass 14.
3. Pass 15 should unify terms for label/target, feature, parameter, loss/objective, training/validation/test, generalisation, shift/drift, embedding/similarity, token, attention, transformer and foundation model.
4. Pass 16 should validate statistical claims, metric definitions, probability/calibration wording and emerging AI terminology against authoritative sources.
5. Visual briefs must retain mathematical direction, uncertainty and model-versus-application distinctions; no image production is authorised by this audit.

## Approval and production boundary

This pass is audit evidence, not author acceptance of new wording. All prior approvals remain unchanged. No teaching text, visual brief, concept order, artwork, reader-page status or production gate changed.

## Coverage and limitations

Reviewed the live blueprint range 067–099 and governing standards at SME/teaching-design level, incorporating previous Part 5–7 editorial approvals. This is not a complete external-source fact-check, full line-by-line companion-page audit, image proof or reader study.

**Next:** Pass 13 — SME and Beginner-Teaching Audit, DNAI-100–132.