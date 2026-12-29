# Readiness Programme — Pass 2: Concept-Level Teaching Quality Audit

**Project:** The Visual Handbook of Data & AI  
**Author:** Ankit Rathi  
**Date:** 28 December 2026  
**Branch:** `main`  
**Status:** Complete — first-pass audit of all 112 existing blueprints; no unsupported blanket approval granted

## 1. Purpose

Evaluate the teaching design of every existing topic blueprint (DNAI-001–112) as the next quality gate after the architecture audit. This pass checks whether each concept has a clear teaching responsibility, an intelligible beginner entry point, a defensible position in the learning sequence, explicit prerequisites and boundaries, and a suitable role for examples and later visual storytelling.

The 20 not-yet-authored concepts (DNAI-113–132) cannot be audited as completed blueprints. They must follow the same standard when drafted.

## 2. Scope and evidence

The audit covered all 112 existing topic files, using their identity, Part/position, prerequisite declarations, purpose, teaching-responsibility/central-idea sections, and available boundary/visual-intent sections. The review also considered the canonical 132-concept architecture, Part transitions, Pass 0 and Pass 1 records, current Roadmap, Project Bible and Visual Production Plan.

**Important scope distinction:** this was a complete first-pass teaching-design and dependency audit across all 112 files, not a final technical fact-check of every sentence, a line-by-line copy-edit, an external-source verification of every claim, or a standalone visual-independence assessment of every proposed image. Those require the detailed concept and production gates later in the programme. No blueprint is newly declared author-approved by this audit; existing approval states remain unchanged.

## 3. Overall result

The 112 existing blueprints show a generally coherent teaching design. Most concepts state a distinct purpose and central idea, identify prerequisites and neighbouring topics, and set boundaries against adjacent concepts. The design becomes more explicit from Part 4 onward, where the teaching-responsibility structure helps distinguish why a topic deserves its own page.

No evidence in this first-pass review justifies changing the nine-Part, 132-concept architecture or adding another concept solely to fill a perceived gap.

The existing teaching sequence is retained. The highest-value work is to improve clarity, consistency and prerequisite discipline within individual blueprints, not to expand the curriculum.

## 4. Findings and decisions

### TQ-01 — Visual independence must become an explicit per-concept test

**Finding:** Many blueprints already state the central idea, suggested composition and what belongs in the companion page. However, the strength and explicitness of the standalone-image requirement varies across the older and newer topic formats.

**Decision:** Apply the book-wide rule from the Readiness Programme: the visual note must independently communicate the concept's definition, essential structure/relationship/process, and a meaningful example or qualification where needed. Companion text deepens and contextualises; it must not supply the missing central explanation.

**Action:** This is formalised in the handover and remains a required input to Pass 3. Do not add a redundant checklist to every topic file until the visual-independence audit determines the exact gaps.

### TQ-02 — Prerequisites must distinguish essential knowledge from helpful context

**Finding:** Prerequisite lists are useful but can become overly broad if every related concept is labelled a prerequisite. Conversely, a prerequisite should not be assumed merely because it appears earlier in the book.

**Decision:** In subsequent detailed review, classify prerequisites as:
- **Essential:** the reader needs this idea to understand the new concept.
- **Helpful:** it provides context but can be briefly recalled or explained.
- **Applied later:** the concept uses the idea but does not require formal mastery beforehand.

Do not force a new concept or reorder the book to solve a dependency that can be handled with a short bridge or reminder.

**Watchpoints:** DNAI-076 has a wide prerequisite set; check whether each item is essential or merely helpful. DNAI-075's dependency on DNAI-064 optimisation should be tested against the intended decision-analysis teaching depth. DNAI-105's dependency on embeddings should not imply that semantic retrieval always requires vector search. These are review questions, not confirmed errors.

### TQ-03 — Mathematical foundations need an applied sufficiency check

**Finding:** DNAI-061–64 provide a deliberate bridge into probability, statistics and ML. Their placement is sound, but the architecture alone cannot prove that the explanations teach enough for the later use.

**Decision:** Pass 2's next detailed content review should verify the actual notation, examples and minimum operations required by DNAI-065–75, DNAI-082–83, DNAI-089, DNAI-091 and the generative-AI material. Preserve conceptual intuition; do not turn the book into a formal mathematics textbook.

### TQ-04 — Avoid collapsing related but distinct concepts

The following boundaries must remain explicit during detailed editing and visual production:

- DNAI-009 representation/format/encoding versus DNAI-010 organisation categories.
- DNAI-011 metadata versus DNAI-012 schema, semantics and vocabulary.
- DNAI-028 database versus DBMS; DNAI-029 modelling versus DNAI-030 relational implementation.
- DNAI-033 ingestion versus DNAI-034 transformation versus DNAI-035 ETL/ELT.
- DNAI-036 batch versus DNAI-037 streaming and CDC.
- DNAI-038 pipeline versus orchestration.
- DNAI-044 architecture versus DNAI-045 domains/ownership and DNAI-046 data products.
- DNAI-047 Data Mesh versus DNAI-048 Data Fabric; explain these as distinct approaches, not competing products or synonyms.
- DNAI-052 lineage versus provenance; DNAI-053 quality/validation versus DNAI-054 observability.
- DNAI-061–64 mathematical vectors/matrices versus DNAI-091 learned embeddings.
- DNAI-069 estimation/uncertainty versus DNAI-070 hypothesis testing.
- DNAI-071 association/regression/causation versus DNAI-072 experiments.
- DNAI-076 AI/ML/deep learning versus later model families and application patterns.
- DNAI-081 data splits versus DNAI-092 evaluation/calibration.
- DNAI-087 distribution shift versus model drift.
- DNAI-094 neural networks/sequence models versus DNAI-098 transformer architecture.
- DNAI-096 next-token prediction versus DNAI-104 decoding.
- DNAI-105 retrieval/semantic search versus DNAI-106 vector search versus DNAI-107 RAG.
- DNAI-108 hallucinations/limitations versus DNAI-109 evaluation.
- DNAI-110 inference versus DNAI-111 production operations.
- DNAI-112 human-centred AI applications versus DNAI-113 onward agentic systems.

These are teaching-boundary controls, not a claim that all neighbouring blueprints contain errors.

### TQ-05 — Agent terminology needs careful staging

DNAI-080 Reinforcement Learning uses the term agent in its established machine-learning sense. Part 8 later introduces AI agents and agentic systems in an application/system-design sense.

**Decision:** Preserve the distinction. Explain that an RL agent is an entity that selects actions in an environment to learn a policy; this does not make every RL agent equivalent to a modern tool-using agentic application. Avoid teaching the Part 8 architecture prematurely in DNAI-080.

### TQ-06 — Data-product teaching should stay consumer-centred

DNAI-046's central idea correctly starts with an identified consumer and useful outcome. Preserve that orientation when reviewing its full examples and visual brief. A data product is not merely a dataset, pipeline or catalogue entry; the offering includes the context, ownership, access, quality expectations, documentation and support needed for use.

### TQ-07 — Time-sensitive technology topics need stable framing

Data Mesh, Data Fabric, MCP, model adaptation, agent orchestration and generative-AI operating practices should be framed as concepts, approaches or examples with clear limits. Avoid vendor-specific assumptions and claims that will age quickly. Technical fact-checking and references belong to the later technical/source audit.

### TQ-08 — Part 4/5 series-label metadata is inconsistent with later approvals

**Finding:** Several Part 4 and Part 5 topic files still say their series label is pending/unconfirmed, while the Roadmap records the labels as subsequently confirmed and other files already use the confirmed labels.

**Action required:** Reconcile the affected topic-file headers against the exact labels in `PROJECT_BIBLE.md` before visual briefs are released. Do not invent labels or make ad hoc variations. This is a repository/status correction, not a teaching-content change.

### TQ-09 — Older and newer blueprint formats differ

**Finding:** Earlier files use a simpler purpose/core teaching/boundaries structure; later files use a more explicit teaching-responsibility framework.

**Decision:** Do not mass-convert every topic into a larger template merely for cosmetic uniformity. The minimum information matters more than identical headings. During detailed topic review, add only missing teaching information: central idea, learner entry point, example, limits, prerequisite rationale, image responsibility and companion-text division.

## 5. Cross-Part teaching progression

- **Part 1:** Strong first-principles progression from reality and observation to data, information, meaning and shared description. Preserve the boundary against prematurely teaching storage and computing.
- **Part 2:** Moves from digital representation to hardware, software, algorithms, data structures, services, networks and distributed systems. Algorithms remain conceptually understandable without requiring programming-language mastery.
- **Part 3:** Moves from storage and databases through modelling, query, ingestion, transformation, processing, analytical storage and operations. Keep the operational concepts distinct.
- **Part 4:** Moves from system architecture to organisational ownership, products, platforms, contracts, discovery, lineage, quality, lifecycle and governance. Maintain the consumer and accountability perspectives.
- **Part 5:** Moves from analytics questions and measurement through mathematics, probability, statistics, causal reasoning, forecasting and decisions. Mathematical accessibility is the principal content-depth check.
- **Part 6:** Moves from AI/ML distinctions and task framing through learning approaches, training, generalisation, model types, evaluation and operation. Preserve the ML lifecycle and avoid treating model evaluation as one metric.
- **Part 7:** Moves from neural-network and language-model foundations to adaptation, prompting, decoding, retrieval, limitations, evaluation, inference and operations. Avoid conflating a model with the application around it.
- **Part 8:** Only DNAI-112 is currently authored in this range. DNAI-113–122 must preserve the distinction between human-centred applications, agent capabilities, autonomy, tools, planning, orchestration, protocols and controls.
- **Part 9:** DNAI-123–132 remain to be authored. Their blueprints must integrate trust responsibilities across the book rather than suggesting safety, privacy or fairness begins only in the final Part.

## 6. Repository usability audit

- The current folder structure remains proportionate; no reorganisation is recommended.
- The Roadmap remains the single live status source; the architecture remains the sole learning map; topic files remain the home of detailed teaching.
- The handover must be refreshed because its former "Next editorial checkpoint" predates the Readiness Programme.
- Part 4/5 label status must be reconciled in affected topic headers.
- Keep historical editorial pass numbers and Readiness Programme pass numbers explicitly distinct.
- Do not create another status dashboard or duplicate the full concept inventory in the handover.

## 7. Actions and carry-forward

1. Update `CONTEXT_HANDOFF.md` with the Readiness Programme, current status, quality rules, unresolved issues, approval rules and exact next action.
2. Update the Roadmap to record Readiness Pass 2 completion and the bounded scope of this first-pass review.
3. Reconcile Part 4/5 label statements in topic files before their visual-production use.
4. In Pass 3, audit every concept for standalone visual teaching and explicit companion-text responsibilities.
5. In the detailed topic/content work, validate prerequisite necessity, mathematics sufficiency, examples, limits and technical accuracy. Do not mark a blueprint newly approved without author approval.

## 8. Completion statement

**Readiness Programme Pass 2 is complete as a first-pass teaching-design audit of all 112 existing topic blueprints.** It establishes cross-book teaching standards, confirms the broad progression, records boundary and prerequisite watchpoints, and identifies repository inconsistencies.

It does **not** certify every sentence, example, equation or technical claim as finally fact-checked; nor does it constitute author approval of pending drafts. The next visual-independence pass and the later technical/source audit remain mandatory. Existing approvals and draft states are unchanged.

**Next:** Readiness Programme Pass 3 — Visual Independence and Storytelling Audit. Evaluate what each sketch note must teach independently, what belongs in the companion text, and whether existing briefs specify that division clearly. Include the recurring repository audit.
