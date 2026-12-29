# Whole-Book Readiness Pass 15 — Terminology and Example Continuity Audit (DNAI-001–132)

**Project:** The Visual Handbook of Data & AI  
**Author / brand:** Ankit Rathi / From Data To Decisions  
**Date:** 29 December 2026  
**Status:** Complete — findings and editorial recommendations recorded; no approved teaching content silently edited.  
**Scope:** Terminology continuity, definition reuse, abbreviation handling, examples and scenario continuity, labels/diagram vocabulary, concept hand-offs and beginner-facing consistency across all 132 canonical concepts.  
**Basis:** Live 132-topic blueprint inventory; Passes 10–14; governing Project Bible, Knowledge Architecture, Roadmap and Handoff; representative blueprint inspection and cross-concept boundary/teaching audits. This is an editorial consistency audit, not a full corpus-wide string-diff, glossary proof, image pixel review or external fact/source audit.

## 1. Executive result

The nine-Part / 132-concept learning journey remains coherent. No concept addition, removal, split, merge, renumbering or reorder is recommended. The book's vocabulary should be **consistent where concepts share a meaning, but intentionally distinct where adjacent concepts teach different things**. Reusing one example everywhere would make the book feel mechanically templated and could blur domain boundaries.

The strongest existing continuity device is a small set of familiar examples (garden/Maple plant, library/member/book/loan, photograph/editing, and organisational/data workflows). These work as anchors when reused with clear progression, not as a compulsory single “book-wide story”.

## 2. Continuity rules confirmed

- Define a term at its first necessary teaching point; later concepts may recall it briefly, but should not re-teach its full definition unless the meaning genuinely changes by context.
- Keep a shared term's core meaning stable, and explicitly name any narrower technical use (for example, “memory” in the everyday computer sense versus context or persistent application memory in agent systems).
- Use a term of art only after a plain-language explanation; avoid introducing an acronym as if it were a beginner's prerequisite.
- Expand acronyms at first meaningful use in each standalone visual/page. Do not assume the reader remembers an acronym from a distant Part.
- Distinguish a process/procedure, a program, a running process, a workflow and an agent loop; they may all involve steps but are not synonyms.
- Reuse the same scenario only when the new concept adds a different layer of explanation. Keep example values, entities, units, outcomes and assumptions stable within each individual worked example.
- A diagram label must agree with the blueprint's teaching term and its relationship/arrow meaning. Shortening for visual legibility is acceptable only if it does not change the concept.
- Cross-links and “helpful context” should not be written as hidden prerequisites. Recall earlier ideas with accessible wording.

## 3. High-value continuity watchpoints

### A. Part 1 → Part 2: world, observation, representation, data
Keep the sequence and terms distinct:
- Reality / event / observation (DNAI-001)
- Observation / measurement / attribute / value / unit (DNAI-002)
- Entity / attribute / relationship (DNAI-003)
- Data / information / meaning and representation (DNAI-004 onward)
- Format / encoding / schema / semantics / vocabulary / metadata (DNAI-009–012)
- Bit / binary digit / byte / digital representation (DNAI-013)

**Recommendation:** In examples and visual labels, do not use “observation”, “measurement”, “data” and “information” interchangeably. A measurement is a way of determining a selected attribute value; data is a representation; information concerns interpreted meaning in context. Preserve DNAI-002's approved “more specific” wording rather than suggesting measurement automatically makes an observation more precise or accurate.

### B. Part 2: software and computational vocabulary
Watch the nearby terms that beginner readers may collapse:
- Hardware vs software; CPU vs whole computer (014)
- Working memory vs persistent storage (015)
- Operating system vs application; program vs process (016)
- Programming language vs source code vs compiler/interpreter/runtime vs running program (017)
- Algorithm vs program; input, steps, decision/repetition, output and stopping condition (018)
- Data structure vs algorithm (019)
- File vs folder/path and file format (020–021)
- Network, Internet, API and distributed system/coordination (022–026)

**Recommendation:** Keep “process” context-qualified: DNAI-016's running program process is not the generic sequence of steps in a business process or workflow. Avoid saying source code is directly executed by hardware in every implementation. Do not describe API, network and distributed coordination as interchangeable “connections”.

### C. Part 3: data-system terms
Retain clear distinctions across:
- Database vs DBMS vs application (028)
- Domain/data model vs diagram vs schema vs physical implementation (029–030)
- Relational vs non-relational data models (030–031)
- Query vs SQL and other query interfaces (032)
- Ingestion vs transformation vs ETL/ELT (033–035)
- Batch vs streaming vs change data capture (036–038)
- Orchestration vs execution of a data task (039)
- Quality vs observability/monitoring vs diagnosis/lineage (040–043)
- Data warehouse, lake, lakehouse, Mesh, Fabric, platform, catalogue, lineage, master/reference data and retention/governance (044–057)

**Recommendation:** In example flows, name the operation actually being illustrated. Do not label all movement “ETL”, all near-real-time work “streaming”, all dependency context “monitoring”, or all central data architectures “platforms”. Pass 14 boundary classifications remain the controlling guide.

### D. Part 4–5: organisation, analysis and decision language
Keep “business meaning”, data ownership/stewardship, quality controls, metrics/KPIs, descriptive analysis, estimation, hypothesis testing, correlation, regression, causation, experiment, bias/confounding, forecast and decision analysis separate.

**Recommendation:** Use “metric” for a defined measure and “KPI” only when it is explicitly tied to a goal or performance responsibility. Do not imply correlation establishes causation, a p-value is the probability the hypothesis is true, a forecast is certainty, or an analysis itself makes the decision. Use consistent scenario assumptions when comparing options, costs, benefits and uncertainty.

### E. Part 6: machine learning
Continuity matters for:
- AI / ML / deep learning as related but non-identical categories (076)
- Problem framing, target/label, feature and example/record (077)
- Supervised, unsupervised and reinforcement learning (078–080)
- Training / validation / test roles (081)
- Model, parameter, loss/objective and training/optimisation (082–083)
- Generalisation, overfitting/underfitting, regularisation and leakage (084–086)
- Distribution shift vs model drift (087)
- Classification vs regression; clustering vs dimensionality reduction; tree vs ensemble (088–090)
- Vector vs embedding (091)
- Evaluation vs calibration vs deployment/monitoring (092–093)

**Recommendation:** Keep one consistent train/validation/test framing across examples, and never let a test set become a tuning set in later examples. Treat “feature importance” as a term requiring a concise local definition or explicit reference in DNAI-127; it is not a standalone canonical concept ID. Pass 14's helpful-vs-essential prerequisite distinctions remain intact.

### F. Part 7–8: GenAI and agentic systems
Maintain precise boundaries:
- Neural network/sequence model → tokenisation → language model/next-token prediction → attention/self-attention → transformer → foundation/LLM/multimodal model (094–099)
- Pre-training vs fine-tuning/instruction tuning/alignment (100–101)
- Context window/positional information vs prompt (102–103)
- Sampling/temperature/decoding (104)
- Information retrieval/semantic search vs vector search vs RAG (105–107)
- Hallucination/model limitation vs evaluation vs inference/cost vs operating a deployed system (108–111)
- Human-centred application/interaction vs agent system (112–113)
- Observe–reason–act feedback loop vs task planning/decomposition vs tool call vs workflow orchestration vs multi-agent collaboration (114–119)
- MCP connection standard vs tool itself vs permissions/sandbox/human approval (120–121)
- Agent evaluation/reliability/recovery vs generative model evaluation and ordinary application monitoring (122)

**Recommendation:** Avoid using “memory” unqualified in DNAI-117 when distinguishing current context, conversation history, external/persistent storage and application state. Define which is meant in each diagram. Keep embeddings and vector search helpful, not universal prerequisites for retrieval/RAG. Do not imply an agent loop is necessarily autonomous, always iterative, or equivalent to a deterministic workflow.

### G. Part 9: trust vocabulary
Security, privacy, governance, fairness, transparency, interpretability, explainability, provenance, auditability, reproducibility, robustness, reliability, resilience, safety, misuse, oversight, risk controls and compliance overlap but are not synonyms.

**Recommendation:** Use a short, stable contrast in each topic's opening or diagram where terms are likely to be confused. Part 9 is an interacting framework, not a strict sequence in which each later concept depends on all earlier ones. Keep legal/regulatory examples dated and jurisdiction-qualified; external source review remains Pass 16.

## 4. Example continuity assessment

| Example family | Strong use | Continuity risk to avoid |
|---|---|---|
| Garden / Maple plant | Reality, observation, measurement, data representation, records, algorithms and simple ML/forecasting | Treating every example as the same dataset or silently changing plant, attribute, unit or outcome |
| Library / member / book / loan | Entity-relationship foundations, modelling, relational keys, database/DBMS, queries and data governance | Inconsistent MemberID/BookID/LoanID meaning; using “borrow” and “loan” as entity/relationship/table without stating role |
| Photograph / image editing | Bits/bytes, hardware, memory/storage, OS, software execution, digital content and GenAI systems | Implying the image is a short bit string, one byte equals a character, every operation follows a rigid pipeline, or all edits save only on explicit command |
| Business/organisation examples | Metrics, analytics, decision, governance, model deployment and operational risk | Reusing names or numbers without source/assumption; treating KPI, target, metric, decision and outcome as equivalent |

A “running example” should be local to a topic or connected cluster, not a rigid requirement across all 132 concepts. Different examples can improve transfer if they are natural, culturally accessible and sufficiently explained.

## 5. Editorial recommendations (approval required before changing approved teaching text)

1. During Pass 20 companion-text review, assemble a **lightweight term-and-acronym index** from existing approved concepts; do not create a duplicate canonical glossary or alter architecture. A supporting glossary page may be considered only if it serves reader navigation and has a clear source-of-truth owner.
2. Add a compact editorial check to future companion-page reviews: first-use definition, acronym expansion, previous/next concept distinction, example assumptions/units, and diagram-label alignment.
3. Review DNAI-117 “memory” language and DNAI-127 “feature importance” wording in the existing approved blueprint context before any future revision; do not edit silently.
4. In visual-brief review (Passes 17–19), check that diagram labels use canonical term forms and that arrows distinguish “represents”, “contains”, “refers to”, “requests”, “transforms”, “predicts”, “retrieves”, “approves” and “enforces” rather than a generic arrow.
5. Use cross-Part example reuse selectively; preserve each topic's own example when it makes the concept clearer.

## 6. Disposition and limits

- All 132 concept IDs are covered by this whole-book continuity audit.
- Nine-Part / 132-concept architecture retained.
- No teaching text, example, prerequisite field, visual brief, artwork, approval state, selected asset or reader-page status changed.
- No image generated, edited or released.
- This pass does not claim a complete automated terminology frequency report, exhaustive glossary build, line-by-line proof of every page, external source/legal fact-check, pixel-level image inspection, print proof or user study.
- Recommended follow-up: Pass 16 — Source and Evidence Audit across all 132 concepts, with particular focus on technical claims, evolving GenAI practice, security and jurisdiction/date-specific regulation.

**Repository report:** `pilot/WHOLE_BOOK_READINESS_PASS_15_TERMINOLOGY_AND_EXAMPLE_CONTINUITY_AUDIT_DNAI_001_132.md`
