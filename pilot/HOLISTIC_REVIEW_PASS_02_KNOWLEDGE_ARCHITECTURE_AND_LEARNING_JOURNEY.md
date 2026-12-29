# Holistic Review Pass 02 — Knowledge Architecture and Learning Journey Revalidation

**Date:** 29 December 2026  
**Branch:** `main`  
**Scope:** Revalidate the canonical nine-Part/132-concept learning architecture against the Project Bible, completed Readiness Pass 1–3 findings, current topic blueprints and live repository metadata. Correct confirmed cross-document metadata drift without renumbering concepts or changing approved teaching content.

## 1. Overall architecture decision

**Retain the nine-Part, 132-concept architecture.** The current progression moves from the world and data, through computing and data systems, into organisational data practice, analytics and mathematical foundations, machine learning, generative AI, agents/applications and trustworthy data/AI.

The canonical sequence remains in `KNOWLEDGE_ARCHITECTURE.md`. This pass did not identify evidence strong enough to justify adding, removing, merging, splitting or renumbering concepts. Existing Readiness Pass 1 already examined the full 132-concept map, Part hand-offs, pacing, mathematics bridge and concept boundaries; this pass revalidated its current status against the live repository and carried forward the unresolved detailed watchpoints rather than duplicating the earlier audit.

## 2. Coverage and evidence

Re-read/revalidated:
- `KNOWLEDGE_ARCHITECTURE.md` — all nine Parts and the 132-concept sequence.
- `PROJECT_BIBLE.md` — released VISUAL-IDENTITY v1.0, exact Part/series labels and the image/companion responsibilities.
- `pilot/READINESS_PASS_1_EDITORIAL_ARCHITECTURE_AUDIT.md`.
- `pilot/READINESS_PASS_2_TEACHING_QUALITY_AUDIT.md`.
- `pilot/READINESS_PASS_3_VISUAL_INDEPENDENCE_AND_STORYTELLING_AUDIT.md`.
- Selected current blueprints for Part 4/5 metadata, DNAI-075, DNAI-076, DNAI-080, DNAI-091 and DNAI-105.
- The current GitHub tree and topic-file inventory.

The canonical map contains 132 concepts. Topic blueprints currently exist for DNAI-001–112; DNAI-113–132 remain planned and must be authored and reviewed before their content can be treated as complete. Existing Part overview/recap coverage is Parts 1–7; Parts 8–9 synthesis pages remain future work.

## 3. Confirmed corrections applied

### Part 4 — Organising data

The Project Bible already confirms the exact series label `ORGANISING DATA • DNAI-XXX`. Several Part 4 blueprints still said the label was pending or unconfirmed. Corrected the required visual-header metadata in:
- DNAI-045 — Data Domains and Ownership
- DNAI-046 — Data Products
- DNAI-047 — Data Mesh
- DNAI-048 — Data Fabric
- DNAI-049 — Self-Service Data Platforms
- DNAI-050 — Data Contracts and Interoperability
- DNAI-051 — Data Catalogues and Business Glossaries
- DNAI-052 — Data Lineage and Provenance
- DNAI-053 — Data Quality and Validation
- DNAI-055 — Master and Reference Data
- DNAI-056 — Data Lifecycle, Retention and Archival
- DNAI-057 — Data Stewardship and Governance

DNAI-044 and DNAI-054 already carried the correct label and were left unchanged.

### Part 5 — Learning from data

The Project Bible already confirms `LEARNING FROM DATA • DNAI-XXX`. Corrected the required visual-header metadata in DNAI-058–075 (18 blueprints). DNAI-075's Part title was also aligned from the variant “Learning from Data and Making Decisions” to the canonical Part title “Learning from Data”. No teaching text, examples, visual briefs, approval decisions or concept IDs were changed.

These are metadata reconciliations against an already-approved governing source, not new series-label decisions.

## 4. Architecture and teaching watchpoints retained for detailed editorial review

The following are review questions or risks, not all confirmed defects. Existing author approvals remain intact; any substantive change to approved teaching content requires a clearly recorded editorial decision.

1. **DNAI-075 — Decision Analysis:** Its prerequisite list includes DNAI-064 Calculus, Gradients and Optimisation. The blueprint itself correctly distinguishes mathematical optimisation from the broader decision context. Calculus may be helpful context rather than essential prerequisite knowledge. Reassess the prerequisite classification before the next integrated Part 5 edit; do not imply decision analysis requires calculus.
2. **DNAI-076 — AI, ML and Deep Learning:** Its prerequisite list is broad (data, knowledge, algorithms, analytics, mathematical thinking, probability, sampling and decision analysis). The core nested-set explanation is beginner-accessible. Classify which prerequisites are essential versus helpful context so readers are not told they must master every earlier discipline before understanding the AI/ML distinction.
3. **DNAI-105 — Information Retrieval and Semantic Search:** It lists DNAI-091 Vectors and Embeddings as a prerequisite, while its own teaching correctly says semantic search may use embeddings and that lexical search remains useful. Embeddings should not be presented as necessary for all semantic search or all information retrieval. Reclassify DNAI-091 as helpful context if the intended teaching does not depend on vector mathematics.
4. **DNAI-080 — Reinforcement Learning:** Preserve the established machine-learning meaning of an RL agent. It is not synonymous with a modern tool-using or agentic application in Part 8.
5. **DNAI-091 — Vectors and Embeddings:** Preserve the distinction between mathematical vectors/matrices (DNAI-063) and learned vector representations; embedding dimensions are not usually human-readable feature labels.
6. **Part 9 series label:** The Project Bible intentionally leaves the Part 9 visual series label unconfirmed. Do not infer one from the Part title or invent a label. Confirm centrally before visual production.
7. **Twenty unauthored concepts:** DNAI-113–132 are still planned, not audited as completed topic blueprints. Their authoring must preserve the distinction between agents, observe–reason–act abstractions, tools, planning, state/memory, workflows, multi-agent systems, MCP, permissions and evaluation, and then the distinct trust disciplines in Part 9.

## 5. Cross-concept boundaries to protect

The earlier Readiness Pass 2/3 findings remain the controls for detailed review. In particular:
- Representation/format/encoding versus organisation categories.
- Metadata versus schema, semantics and vocabulary.
- Ingestion versus transformation versus ETL/ELT.
- Batch versus streaming/CDC; pipeline versus orchestration.
- Data Mesh versus Data Fabric; domains/ownership versus data products/platforms.
- Lineage versus provenance; data quality/validation versus observability.
- Mathematical vectors/matrices versus learned embeddings.
- Statistics and association versus causal inference and experiments.
- Model evaluation/calibration versus generative-AI and agent evaluation.
- Information retrieval versus vector search versus RAG.
- RL agents versus agentic application systems.
- AI governance, risk controls, human oversight and regulation/compliance.

These distinctions should be checked at the point where the actual examples, diagrams and explanations are reviewed—not simply copied as a checklist into every blueprint.

## 6. Limitations

This pass is a current architecture and metadata revalidation, not a replacement for the earlier full architecture audit or detailed content review. It does not:
- Re-fact-check every sentence, formula or example in 112 blueprints.
- Audit the 20 unauthored concepts as if their blueprints existed.
- Reapprove any topic teaching text or visual brief.
- Inspect all rendered image binaries.
- Verify every Markdown link in the complete repository.

The next detailed content passes must perform those checks in concept batches and record exact file coverage.

## 7. Next pass

**Holistic Review Pass 03 — Detailed SME and Beginner-Teaching Audit, DNAI-001–026.** Review the complete topic blueprints for the first two Parts in manageable batches. Check definitions, mechanisms, assumptions, examples, limitations, misconceptions, essential/helpful prerequisites, boundaries, visual brief feasibility and companion-text responsibilities. Compare neighbouring topics for duplication and missing bridges. Do not mass-rewrite files or change already-approved content silently; record each finding with severity and a proposed correction, then integrate only clear, evidence-backed changes under the existing approval rules.

---
