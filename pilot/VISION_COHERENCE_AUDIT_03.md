# Vision & Coherence Audit 03

**Date:** 27 December 2026  
**Checkpoint:** After Pass 9 — Part 6A.  
**Status:** Audit completed; repository status corrections integrated.  
**Scope:** Parts 1–5, cumulative 132-concept architecture, hand-off into Part 6, concept-boundary integrity, publication-page system, visual identity dependencies, repository navigation and status accuracy.

## 1. Purpose and baseline

VCA-03 applies the principles in PROJECT_BIBLE.md and the standards established by VCA-01 and VCA-02. The governing test is **simplicity with sufficient depth**: remove what does not help, but retain the explanation, distinctions, examples and qualifications needed for a beginner to understand accurately.

This is a cumulative coherence audit, not a replacement for the detailed topic-by-topic editorial reviews recorded in earlier passes. Evidence includes the canonical learning map, accepted Part 1–5 pass records and reader synthesis, current topic blueprints at the Part 5/6 boundary, existing approved reader pages/assets, the Project Bible, roadmap, production plan and repository inventory. The audit does not claim a fresh line-by-line re-edit of every historical paragraph or a pixel-level inspection of every approved image.

## 2. Learning architecture findings

### Parts 1–5: cumulative journey

- **Part 1 — Understanding the world and data:** establishes the distinction between reality, events, observations, representation, information, context and knowledge. The early sequence provides the conceptual foundation before data types, formats, metadata and semantics.
- **Part 2 — Understanding computers and software:** moves from binary and hardware through memory, operating systems, programming, algorithms, software, networks, APIs, distributed systems, cloud, containers and identity. This gives readers the computing substrate without turning the book into a vendor catalogue.
- **Part 3 — Working with data:** progresses from storage and databases through modelling, querying, ingestion, transformation, processing patterns, analytical platforms, testing and operations.
- **Part 4 — Organising and managing data:** extends the view from individual data systems to organisational architecture, domains, products, delivery approaches, contracts, discovery, traceability, quality, observability, shared records, lifecycle and stewardship.
- **Part 5 — Learning from data and making decisions:** now has accepted DNAI-058–75 teaching content and overview/recap. It moves from analytical questions and measurement through mathematics, probability, statistics, causal reasoning, forecasting and decision analysis.
- **Part 5 → Part 6:** the transition is coherent. Part 5 establishes how to frame questions and reason about evidence and decisions; Part 6 introduces systems that learn patterns from data. It does not imply that machine learning replaces measurement, causal reasoning, decision responsibility or human judgement.

No evidence justifies adding, removing, splitting, merging or reordering concepts in Parts 1–5. The nine-Part, 132-concept architecture remains the canonical structure.

## 3. Part 5 acceptance and boundaries confirmed

The author accepted Pass 8. DNAI-068–75 and the Part 5 overview/recap are now marked author-approved in their canonical files and indexes.

The Part 5 distinctions that remain important to the later book are preserved:
- Description of observed data is not inference about a population.
- A p-value is conditional on a null model; it is not the probability that the hypothesis is true.
- Association and regression do not by themselves establish causation.
- Sampling and random assignment are different operations.
- Statistical bias/confounding is distinct from fairness and societal/model bias in Part 9.
- Forecasts estimate possible futures; decisions also require objectives, constraints, values and accountability.
- Part 5 optimisation and decision analysis remain distinct.

## 4. Part 6A boundary review

The new DNAI-076–84 sequence follows the architecture and establishes a clear foundation for the remainder of Part 6:

1. AI / ML / deep learning gives the reader the correct conceptual map.
2. Problem framing establishes the task, example, label, feature and prediction-time context.
3. Supervised, unsupervised and reinforcement learning introduce three distinct approaches.
4. Training, validation and test data establish the roles of data in model development and evaluation.
5. Models, parameters, loss and objectives explain what is being adjusted and what learning seeks to improve.
6. Model training and optimisation explain the repeated update process.
7. Generalisation establishes the goal of useful performance on unseen examples.

Important boundaries are explicit:
- DNAI-076 mentions deep learning only as a subset of ML; neural-network internals belong in Part 7.
- DNAI-077 introduces valid feature timing but leaves the detailed data-leakage lesson to DNAI-086.
- DNAI-078 uses classification and regression only as examples of target types; DNAI-088 owns their fuller treatment.
- DNAI-079 introduces clustering as an example; DNAI-089 owns clustering and dimensionality reduction.
- DNAI-080 distinguishes reinforcement-learning agents from agentic AI applications in Part 8.
- DNAI-081 distinguishes population sampling from development-data splitting and keeps train, validation and test roles separate.
- DNAI-082 defines model/parameters/loss/objective; DNAI-083 explains parameter updates; DNAI-064 remains the general calculus/optimisation foundation.
- DNAI-084 distinguishes ordinary generalisation from distribution shift/drift (DNAI-087), overfitting/underfitting (DNAI-085) and evaluation metrics/calibration (DNAI-092).

The DNAI-084 → DNAI-085 hand-off is especially important: generalisation is the goal; overfitting, underfitting and regularisation explain common challenges and responses. No architecture change is recommended.

## 5. Vision and publication-system alignment

- The project remains first-principles and model/vendor agnostic.
- The one-concept-per-page model is preserved; depth is concept-led, not quota-led.
- Visual briefs have a single central mental model and are not forced into identical panel layouts.
- Companion pages are intended to deepen the visual notes rather than transcribe them.
- The publication-page production system remains a separate but complementary governance layer; the knowledge architecture remains the sole canonical concept map.
- Existing approved artwork and reader pages were not altered by this audit or Pass 9.
- The Part 6 series label remains unconfirmed. This is an explicit identity dependency, not a reason to invent a label or block text-first editorial work.

## 6. Repository issues found and corrections

1. **Pass 8 status drift:** the author accepted Pass 8, but topic records, Part 5 overview/recap, roadmap, index and handoff still showed review pending. These have now been corrected to author-approved.
2. **Part 6A records:** DNAI-076–84 and the Pass 9 completion record are now present as editorial drafts awaiting author review.
3. **Roadmap and handoff:** current active work, topic counts, Pass 8 acceptance and Pass 9 status have been synchronised; the Part 6 series label remains pending.
4. **Production status:** no Pass 9 image or reader page exists, and none is represented as approved. Book-wide visual production remains gated.

## 7. Decisions left unchanged

- Nine Parts and 132 concepts, with canonical IDs and order.
- One worthwhile concept per visual note/page.
- The separate roles of topic blueprint, reader page, visual asset, Part overview/recap and whole-publication page register.
- The distinction between editorial approval and illustration/publication readiness.
- No new standalone concept is added to Parts 1–5 as a result of this audit.

## 8. Outcome

**No learning-architecture change is recommended.** The cumulative journey through Part 5 remains coherent, the transition into machine learning is well prepared, and the Part 6A sequence has clear concept boundaries. The principal corrections are status and handoff accuracy. The Part 6 series label and book-wide visual production release remain unresolved author/production gates.

## 9. Next checkpoint

VCA-04 is scheduled after Pass 12 and will review Parts 1–7, including generative-AI concept boundaries, while checking cumulative repository and publication coherence.
